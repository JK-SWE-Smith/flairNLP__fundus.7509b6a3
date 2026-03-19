import datetime
import re
from typing import List, Optional

from lxml.etree import XPath

from fundus.parser import ArticleBody, BaseParser, Image, ParserProxy, attribute
from fundus.parser.utility import (
    extract_article_body_with_selector,
    generic_author_parsing,
    generic_date_parsing,
    generic_topic_parsing,
    image_extraction,
)


class KleineZeitungParser(ParserProxy):
    class V1(BaseParser):
        _paragraph_selector = XPath("//div[@class='w-full prose']/p")
        _subheadline_selector = XPath("//div[@class='w-full prose']/h2")
        _summary_selector = XPath("//div[contains(@class, 'article-lead')]")

        @attribute
        def body(self) -> Optional[ArticleBody]:
            return extract_article_body_with_selector(
                self.precomputed.doc,
                summary_selector=self._summary_selector,
                subheadline_selector=self._subheadline_selector,
                paragraph_selector=self._paragraph_selector,
            )

        @attribute
        def authors(self) -> List[str]:
            return generic_author_parsing(self.precomputed.ld.bf_search("author"))

        @attribute
        def publishing_date(self) -> Optional[datetime.datetime]:
            return generic_date_parsing(self.precomputed.ld.bf_search("datePublished"))

        @attribute
        def title(self) ->Optional[str]:
            """TODO: Implement this function"""
            return self.precomputed.ld.bf_search("title")

        @attribute
        def topics(self) -> List[str]:
            return generic_topic_parsing(self.precomputed.meta.get("keywords"))

        @attribute
        @attribute
        def images(self) -> List[Image]:
            return image_extraction(self.precomputed.doc)
