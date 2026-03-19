import re
from datetime import datetime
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
    strip_nodes_to_text,
)


import re
from datetime import datetime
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
    strip_nodes_to_text,
)


class KlasseGegenKlasseParser(ParserProxy):


    class V1(BaseParser):
        _paragraph_selector = XPath(
            "//div[@class='singleContent ']/p[not((not(text()) and em) or re:test(string(.), '^Zum Weiterlesen:'))] | //ol[@class='footnotesList']/li"
            , namespaces={'re': 'http://exslt.org/regular-expressions'})
        _summary_selector = XPath("//p[@class='singleHeader-excerpt']")
        _subheadline_selector = XPath("//div[@class='singleContent ']/h2")
        _publishing_date_selector = XPath(
            "(//div[@class='metaInfoDateTime']/span)[1]")
        _author_selector = XPath("//ul[@class='metaInfoAuthorList']//li")
        _topic_selector = XPath("//ul[@class='singleTagList']//li")

        @attribute
        def title(self) ->Optional[str]:
            """TODO: Implement this function"""
            selector = XPath("//h1")
            return generic_nodes_to_text(selector(self._html))

        @attribute
        def body(self) ->Optional[ArticleBody]:
            """TODO: Implement this function"""
            return extract_article_body_with_selector(
                self._html,
                paragraph_selector=self._paragraph_selector,
                subheadline_selector=self._subheadline_selector,
                summary_selector=self._summary_selector
            )

        @attribute
        def authors(self) ->List[str]:
            """TODO: Implement this function"""
            return generic_author_parsing(self._author_selector(self._html))

        @attribute
        def publishing_date(self) ->Optional[datetime]:
            """TODO: Implement this function"""
            return generic_date_parsing(self._publishing_date_selector(self._html))

        @attribute
        def topics(self) ->List[str]:
            """TODO: Implement this function"""
            return generic_topic_parsing(self._topic_selector(self._html))

        @attribute
        def images(self) ->List[Image]:
            """TODO: Implement this function"""
            return image_extraction(self._html)
