from http.server import BaseHTTPRequestHandler
from mangaplus import MangaPlus
from mangaplus.constants import Language, Viewer, Quality, Ranking, TitleType, PageType
 
class handler(BaseHTTPRequestHandler):
 
    def do_GET(self):

        client = MangaPlus(lang=Language.ENGLISH, viewer=Viewer.VERTICAL)

        # Register a new device
        device_id = "KindleID"
        client.register(device_id=device_id)

        # Fetch updates titles
        updates_content = client.getUpdates()

        # Fetch all serializing titles
        titles = client.getAllTitlesV3(title_type=TitleType.SERIALIZING)

        # # Get chapter images
        # chapter_data = client.getMangaData(chapter_id=1014090, quality=Quality.SUPER_HIGH)

        self.send_response(200)
        self.send_header('Content-type','text/plain')
        self.end_headers()
        self.wfile.write(", ".join(titles).encode('utf-8'))
        return