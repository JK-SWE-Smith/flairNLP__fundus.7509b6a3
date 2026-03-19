import datetime
import re
from typing import List, Optional

from lxml.cssselect import CSSSelector
from lxml.etree import XPath

from fundus.parser import ArticleBody, BaseParser, Image, ParserProxy, attribute
from fundus.parser.utility import (
    extract_article_body_with_selector,
    generic_author_parsing,
    generic_date_parsing,
    generic_nodes_to_text,
    generic_topic_parsing,
    image_extraction,
)


import datetime
import re
from typing import List, Optional

from lxml.cssselect import CSSSelector
from lxml.etree import XPath

from fundus.parser import ArticleBody, BaseParser, Image, ParserProxy, attribute
from fundus.parser.utility import (
    extract_article_body_with_selector,
    generic_author_parsing,
    generic_date_parsing,
    generic_nodes_to_text,
    generic_topic_parsing,
    image_extraction,
)


class LuxemburgerWortParser(ParserProxy):


    class V1(BaseParser):
        _paragraph_selector = XPath("//p[contains(@class, 'articleParagraph')]"
            )
        _summary_selector = XPath("//h2[contains(@class, 'articleParagraph')]")
        _subheadline_selector = XPath(
            "//h4[contains(@class, 'articleSubheading')]")
        _topic_selector = XPath("//div[contains(@class, 'tag-list')]//a")

        @attribute
        def body(self) ->Optional[ArticleBody]:
            """TODO: Implement this function"""
            return extract_article_body_with_selector(
                self,
                paragraph_selector=self._paragraph_selector,
                summary_selector=self._summary_selector,
                subheadline_selector=self._subheadline_selector,
            )

        @attribute
        def authors(self) ->List[str]:
            """TODO: Implement this function"""
            return generic_author_parsing(self)

        @attribute
        def publishing_date(self) ->Optional[datetime.datetime]:
            """TODO: Implement this function"""
            return generic_date_parsing(self)

        @attribute
        def title(self) ->Optional[str]:
            """TODO: Implement this function"""
            # Try to get title from meta tags first, then fall back to h1
            title_selector = XPath("//meta[@property='og:title']/@content | //meta[@name='title']/@content | //h1[contains(@class, 'articleTitle')]/text()")
            title_nodes = title_selector(self.doc)
            if title_nodes:
                return title_nodes[0] if isinstance(title_nodes, list) else str(title_nodes)
            return None

        @attribute
        def topics(self) ->List[str]:
            """TODO: Implement this function"""
            topic_nodes = self._topic_selector(self.doc)
            return generic_topic_parsing(topic_nodes)

        @attribute
        def images(self) ->List[Image]:
            """TODO: Implement this function"""
            return image_extraction(self)
