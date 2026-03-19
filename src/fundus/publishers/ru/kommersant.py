import re
from datetime import datetime
from typing import List, Optional

from lxml.etree import XPath

from fundus.parser import ArticleBody, BaseParser, ParserProxy, attribute
from fundus.parser.data import Image
from fundus.parser.utility import (
    extract_article_body_with_selector,
    generic_author_parsing,
    generic_date_parsing,
    generic_nodes_to_text,
    generic_topic_parsing,
    image_extraction,
)


class KommersantParser(ParserProxy):


    class V1(BaseParser):
        _summary_selector = XPath('//header/h2')
        _paragraph_selector = XPath(
            "//div[contains(@class, 'article_text_wrapper')]/p[not(contains(@class, 'document_authors') or (not(text()) and b))]"
            )
        _author_selector = XPath("//p[@class='doc__text document_authors']")
        _date_selector = XPath("//meta[@property='article:published_time']/@content")

        @attribute
        def body(self) ->Optional[ArticleBody]:
            """TODO: Implement this function"""
            return extract_article_body_with_selector(
                self,
                paragraph_selector=self._paragraph_selector
            )

        @attribute
        def publishing_date(self) ->Optional[datetime]:
            """TODO: Implement this function"""
            return generic_date_parsing(self._date_selector(self))

        @attribute
        def title(self) ->Optional[str]:
            """TODO: Implement this function"""
            return generic_nodes_to_text(self._summary_selector(self))

        @attribute
        def authors(self) ->List[str]:
            """TODO: Implement this function"""
            return generic_author_parsing(self._author_selector(self))

        @attribute
        def topics(self) ->List[str]:
            """TODO: Implement this function"""
            return generic_topic_parsing(self)

        @attribute
        def images(self) ->List[Image]:
            """TODO: Implement this function"""
            return image_extraction(self)
