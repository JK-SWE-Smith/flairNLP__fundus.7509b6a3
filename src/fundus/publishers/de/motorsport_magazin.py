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
)


class MotorSportMagazinParser(ParserProxy):


    class V1(BaseParser):
        _paragraph_selector: CSSSelector = CSSSelector(
            'section.article-body > p')
        _summary_selector: CSSSelector = CSSSelector('p.teaser')
        _subheadline_selector: CSSSelector = CSSSelector(
            'section.article-body > h2')
        _title_selector: CSSSelector = CSSSelector('h1.headline')
        _author_selector: CSSSelector = CSSSelector('span.author-name')
        _date_selector: CSSSelector = CSSSelector('time[datetime]')
        _topic_selector: CSSSelector = CSSSelector('meta[name="keywords"]')
        _image_selector: CSSSelector = CSSSelector('section.article-body img')

        @attribute
        def body(self) ->Optional[ArticleBody]:
            """TODO: Implement this function"""
            return extract_article_body_with_selector(
                self,
                paragraph_selector=self._paragraph_selector,
                subheadline_selector=self._subheadline_selector,
                summary_selector=self._summary_selector
            )

        @attribute
        def title(self) ->Optional[str]:
            """TODO: Implement this function"""
            title_element = self._title_selector(self._html)
            if title_element:
                return title_element[0].text_content().strip()
            return None

        @attribute
        def authors(self) ->List[str]:
            """TODO: Implement this function"""
            return generic_author_parsing(self._html)

        @attribute
        def publishing_date(self) ->Optional[datetime.datetime]:
            """TODO: Implement this function"""
            return generic_date_parsing(self._html)

        @attribute
        def topics(self) ->List[str]:
            """TODO: Implement this function"""
            return generic_topic_parsing(self._html)

        @attribute
        def images(self) ->List[Image]:
            """TODO: Implement this function"""
            return image_extraction(self._html, self._image_selector)
