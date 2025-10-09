from http.server import BaseHTTPRequestHandler
from viz_manga import VizMangaDetails, VizMangaFetch
 
class handler(BaseHTTPRequestHandler):
 
    def do_GET(self):

        series: Series = Series(None, "one-piece")
        details: VizMangaDetails = VizMangaDetails()

        free_chapter_list = []

        for chapter in details.get_series_chapters(series):
            if chapter.is_free:
                free_chapter_list.append(str(chapter))

        self.send_response(200)
        self.send_header('Content-type','text/plain')
        self.end_headers()
        self.wfile.write(", ".join(free_chapter_list).encode('utf-8'))
        return