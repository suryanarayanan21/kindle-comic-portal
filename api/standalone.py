from mangaplus import MangaPlus
from mangaplus.constants import Language, Viewer, Quality, Ranking, TitleType, PageType

client = MangaPlus(lang=Language.ENGLISH, viewer=Viewer.VERTICAL)

# Register a new device
device_id = "KindleID"
client.register(device_id=device_id)

# Fetch updates titles
updates_content = client.getUpdates()

# Fetch all serializing titles
titles = client.getAllTitlesV3(title_type=TitleType.SERIALIZING)

title_detail = client.getTitleDetail(100246)

# Get chapter images
chapter_data = client.getMangaData(chapter_id=1018557, quality=Quality.SUPER_HIGH)

print(chapter_data['mangaViewer']['pages'][0])