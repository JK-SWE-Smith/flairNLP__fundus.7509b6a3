import datetime
import re
from typing import List, Optional

from lxml.etree import XPath

from fundus.parser import ArticleBody, BaseParser, Image, ParserProxy, attribute
from fundus.parser.utility import (
    extract_article_body_with_selector,
    generic_author_parsing,
    generic_date_parsing,
    image_extraction,
)


class WochenblattParser(ParserProxy):
    class V1(BaseParser):
        _paragraph_selector = XPath(
            "//div[@class='entry-content']/p[position() < last() and not(b)]")
        _subheadline_selector = XPath(
            "//div[@class='entry-content']/*[(self::p or self::h3) and position() < last() and b]"
            )
        _author_selector = XPath("//div[@class='entry-content']/p[last()]")
    
        # Additional selectors for title, date, and images
        _title_selector = XPath("//h1[@class='entry-title'] | //h1[@class='title'] | //title")
        _date_selector = XPath("//time[@datetime]/@datetime | //meta[@property='article:published_time']/@content")
        _image_selector = XPath("//div[@class='entry-content']//img")

        @attribute
        def body(self) -> Optional[ArticleBody]:
            return extract_article_body_with_selector(
                self._paragraph_selector, self._subheadline_selector
            )

        @attribute(priority=1)
        def authors(self) -> List[str]:
            return generic_author_parsing(self._author_selector)

        @attribute
        def publishing_date(self) -> Optional[datetime.datetime]:
            return generic_date_parsing(self._date_selector)

        @attribute
        def title(self) -> Optional[str]:
            title_elements = self._title_selector(self.html)
            if title_elements:
                title_text = title_elements[0].text_content()
                if title_text:
                    return title_text.strip()
            return None

        @attribute
        def images(self) -> List[Image]:
            return image_extraction(self._image_selector)
