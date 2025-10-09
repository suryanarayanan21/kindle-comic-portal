from viz_manga import VizMangaDetails, VizMangaFetch
from dataclasses import dataclass

@dataclass
class Series:
    name: str
    slug: str

    @property
    def link(self) -> str:
        return f"https://www.viz.com/shonenjump/chapters/{self.slug}"

series: Series = Series(None, "one-piece")
details: VizMangaDetails = VizMangaDetails()

free_chapter_list = []

for chapter in details.get_series_chapters(series):
    if chapter.is_free:
        free_chapter_list.append(str(chapter))

print(free_chapter_list)