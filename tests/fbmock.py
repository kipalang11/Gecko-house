"""Mock of Firebase Auth (identitytoolkit + securetoken) and Firestore REST with the
rules from tools/firestore.rules emulated, for Playwright tests."""
import json, re, hashlib, itertools
from urllib.parse import urlparse, parse_qs

MOVED = '{"moved":1}'
ADMINH = hashlib.sha256('geckohouse|name|아빠'.encode()).hexdigest()

class FB:
    def __init__(self):
        self.users = {}      # email -> {uid,pw}
        self.tokens = {}     # idToken/refresh -> uid
        self.c = itertools.count(1)
        self.db = {k: {} for k in ['saves', 'board', 'gifts', 'u_names', 'u_saves', 'u_board', 'u_gifts', 'u_glog', 'u_meta']}
        self.denied = []     # (method, col, id) refused by rules
        self.log = []

    # ---------- auth ----------
    def _tok(self, uid):
        n = next(self.c); it, rt = f'it-{uid}-{n}', f'rt-{uid}-{n}'
        self.tokens[it] = uid; self.tokens[rt] = uid
        return it, rt

    def auth(self, ep, body):
        if ep == 'signUp':
            e = body['email']
            if e in self.users: return 400, {'error': {'message': 'EMAIL_EXISTS'}}
            uid = 'U' + hashlib.md5(e.encode()).hexdigest()[:20]
            self.users[e] = {'uid': uid, 'pw': body['password']}
            it, rt = self._tok(uid)
            return 200, {'localId': uid, 'idToken': it, 'refreshToken': rt, 'expiresIn': '3600', 'email': e}
        if ep == 'signInWithPassword':
            u = self.users.get(body['email'])
            if not u or u['pw'] != body['password']: return 400, {'error': {'message': 'INVALID_LOGIN_CREDENTIALS'}}
            it, rt = self._tok(u['uid'])
            return 200, {'localId': u['uid'], 'idToken': it, 'refreshToken': rt, 'expiresIn': '3600', 'email': body['email']}
        if ep == 'update':
            uid = self.tokens.get(body.get('idToken'))
            if not uid: return 400, {'error': {'message': 'INVALID_ID_TOKEN'}}
            for e, u in self.users.items():
                if u['uid'] == uid:
                    if 'password' in body: u['pw'] = body['password']
                    it, rt = self._tok(uid)
                    return 200, {'localId': uid, 'idToken': it, 'refreshToken': rt, 'expiresIn': '3600', 'email': e}
        if ep == 'delete':
            uid = self.tokens.get(body.get('idToken'))
            for e, u in list(self.users.items()):
                if u['uid'] == uid: del self.users[e]
            return 200, {}
        return 400, {'error': {'message': 'UNKNOWN'}}

    def refresh(self, rt):
        uid = self.tokens.get(rt)
        if not uid: return 400, {'error': {'message': 'INVALID_REFRESH_TOKEN'}}
        it, rt2 = self._tok(uid)
        return 200, {'id_token': it, 'refresh_token': rt2, 'user_id': uid, 'expires_in': '3600'}

    # ---------- rules ----------
    def is_admin(self, uid):
        d = self.db['u_names'].get(ADMINH)
        return bool(uid and d and d['u']['stringValue'] == uid)

    def allowed(self, op, col, id, uid, new, old):
        sv = lambda f, k: (f or {}).get(k, {}).get('stringValue')
        if col == 'u_names':
            if op == 'get': return True
            if op == 'create': return bool(uid) and sv(new, 'u') == uid and set(new) <= {'u', 'e', 'n'} and len(sv(new, 'n') or '') <= 10
            if op == 'delete': return bool(uid) and sv(old, 'u') == uid
            return False
        if col == 'u_saves': return uid == id
        if col == 'u_board':
            if op in ('get', 'list'): return True
            if op == 'delete': return self.is_admin(uid)
            return uid == id and set(new) <= {'n', 'd', 'k', 'g', 'tk', 'b', 't', 'pd', 'pm'} and len(sv(new, 'n') or '') <= 10
        if col == 'u_gifts':
            if op in ('get', 'list'): return bool(uid)
            if op == 'create': return bool(uid) and sv(new, 'f') == uid and set(new) <= {'to', 'f', 'from', 'g', 't'}
            if op == 'delete': return bool(uid) and (sv(old, 'to') == uid or sv(old, 'f') == uid or self.is_admin(uid))
            return False
        if col == 'u_glog':
            if op == 'create': return bool(uid) and sv(new, 'f') == uid and set(new) <= {'f', 'g', 't'}
            if op in ('get', 'list', 'delete'): return self.is_admin(uid)
            return False
        if col == 'u_meta':
            if op in ('get', 'list'): return True
            return self.is_admin(uid)
        if col == 'saves':
            if op == 'get': return True
            if op == 'update': return sv(new, 's') == MOVED
            return False
        if col == 'board': return op in ('get', 'list')
        if col == 'gifts': return op in ('get', 'list', 'delete')
        return False

    # ---------- http ----------
    async def route(self, route):
        req = route.request; u = urlparse(req.url); q = parse_qs(u.query)
        J = lambda o, st=200: route.fulfill(status=st, content_type='application/json', body=json.dumps(o))
        if 'identitytoolkit' in u.netloc:
            ep = u.path.split('accounts:')[-1]
            st, o = self.auth(ep, json.loads(req.post_data or '{}')); return await J(o, st)
        if 'securetoken' in u.netloc:
            body = parse_qs(req.post_data or ''); st, o = self.refresh(body.get('refresh_token', [''])[0]); return await J(o, st)
        m = re.search(r'/documents/([a-z_]+)(?:/([^/?]+))?$', u.path)
        if not m: return await route.fulfill(status=200, body='{}')
        col, id = m.groups(); C = self.db[col]
        h = req.headers.get('authorization', ''); uid = self.tokens.get(h[7:]) if h.startswith('Bearer ') else None
        name = lambda i: 'projects/x/databases/(default)/documents/' + col + '/' + i
        def deny(op):
            self.denied.append((op, col, id)); return J({'error': {'status': 'PERMISSION_DENIED'}}, 403)
        if req.method == 'GET':
            if id is None:
                if not self.allowed('list', col, None, uid, None, None): return await deny('list')
                return await J({'documents': [{'name': name(k), 'fields': v} for k, v in C.items()]})
            if not self.allowed('get', col, id, uid, None, C.get(id)): return await deny('get')
            if id in C: return await J({'name': name(id), 'fields': C[id]})
            return await J({}, 404)
        if req.method == 'DELETE':
            if 'currentDocument.exists' in q and id not in C: return await J({}, 404)
            if not self.allowed('delete', col, id, uid, None, C.get(id)): return await deny('delete')
            C.pop(id, None); return await J({})
        f = json.loads(req.post_data)['fields']
        if 'currentDocument.exists' in q and q['currentDocument.exists'][0] == 'false' and id in C: return await J({}, 400)
        op = 'update' if id in C else 'create'
        if not self.allowed(op, col, id, uid, f, C.get(id)): return await deny(op)
        C[id] = f; self.log.append((op, col, id)); return await J({'name': name(id), 'fields': f})

    def seed_old(self, name, pin, save, board=None):
        oid = hashlib.sha256(f'geckohouse|{name}|{pin}'.encode()).hexdigest()
        self.db['saves'][oid] = {'s': {'stringValue': json.dumps(save)}, 't': {'integerValue': '5'}}
        bid = hashlib.sha256((oid + '|board').encode()).hexdigest()
        b = board or {}
        self.db['board'][bid] = {'n': {'stringValue': name}, 'd': {'integerValue': str(b.get('d', 1))}, 'k': {'stringValue': b.get('k', 'normal')},
                                 'g': {'integerValue': '1'}, 'tk': {'integerValue': '1'}, 'b': {'stringValue': 'normal'}, 't': {'integerValue': '1'}}
        return oid, bid

    def names(self):
        return {v['n']['stringValue']: v['u']['stringValue'] for v in self.db['u_names'].values()}
