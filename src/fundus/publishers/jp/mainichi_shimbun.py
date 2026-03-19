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
    generic_topic_parsing,
    image_extraction,
    normalize_whitespace,
)


class MainichiShimbunParser(ParserProxy):
    class V1(BaseParser):
        _paragraph_selector = CSSSelector('#articledetail-body > p')
        _subheadline_selector = CSSSelector('#articledetail-body > h2')
        _bloat_topic = {'速報'}

        @attribute
        def body(self) ->Optional[ArticleBody]:
            return extract_article_body_with_selector(
                self.html,
                paragraph_selector=self._paragraph_selector,
                subheadline_selector=self._subheadline_selector
            )

        @attribute
        def title(self) ->Optional[str]:
            title_element = self.html.xpath('//div[@class="articledetail-head"]//h1')
            if title_element:
                return normalize_whitespace(title_element[0].text_content())
            return None

        @attribute
        def publishing_date(self) ->Optional[datetime.datetime]:
            return generic_date_parsing(self.html)

        @attribute
        def authors(self) ->List[str]:
            return generic_author_parsing(self.html)

        @attribute
        def topics(self) ->List[str]:
            return generic_topic_parsing(self.html, bloat_topic=self._bloat_topic)

        @attribute
        def images(self) ->List[Image]:
            return image_extraction(self.html)
