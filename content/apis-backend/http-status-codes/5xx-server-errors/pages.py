# NGINX's own 502 page, put together as src/http/ngx_http_special_response.c (release 1.30.9) does it. Run: python3 pages.py
CRLF = "\r\n"
def page(title, version):                                  # server_tokens on: with the version, off: without
    return CRLF.join(["<html>", f"<head><title>{title}</title></head>", "<body>", f"<center><h1>{title}</h1></center>",
                      f"<hr><center>{version}</center>", "</body>", "</html>", ""])
PADDING = ("<!-- a padding to disable MSIE and Chrome friendly error page -->" + CRLF) * 6

print(page("502 Bad Gateway", "nginx/1.30.9").replace("\r", ""))
for title in ("502 Bad Gateway", "503 Service Temporarily Unavailable", "504 Gateway Time-out"):
    a, b = (len(page(title, v)) for v in ("nginx/1.30.9", "nginx"))
    print(f"{title:36} {a} bytes, {b} without the version, {a + len(PADDING)} for Chrome")
