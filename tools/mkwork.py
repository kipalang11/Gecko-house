"""작업용 게코 하우스 만들기: src/index.html + 작업용 표시(밤 잠금 해제·제목·배지).
사용법: python3 tools/mkwork.py 출력파일.html   → 이 파일을 Claude 작업용 아티팩트의 index.html로 올려요."""
import pathlib, sys
R = pathlib.Path(__file__).resolve().parent.parent
s = (R / 'src' / 'index.html').read_text()
def rep(a, b):
    global s
    assert s.count(a) == 1, a[:60]
    s = s.replace(a, b)
rep('<head>', '<head><script>window.__nolock=()=>true</script>')
rep('봄이의 게코 하우스</title>', '봄이의 게코 하우스 (작업용)</title>')
rep('봄이의 게코 하우스</span><small id="sub">', '봄이의 게코 하우스</span> <span style="font:14px Jua;vertical-align:middle;background:#6A5FA8;color:#fff;border-radius:999px;padding:2px 10px">작업용</span><small id="sub">')
out = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '/tmp/gecko_work.html')
out.write_text(s); print('작업용 만듦:', out)
