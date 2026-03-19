import datetime
import re
from typing import List, Optional, Pattern

from lxml.etree import XPath

from fundus.parser import ArticleBody, BaseParser, ParserProxy, attribute
from fundus.parser.data import Image
from fundus.parser.utility import (
    apply_substitution_pattern_over_list,
    extract_article_body_with_selector,
    generic_author_parsing,
    generic_date_parsing,
    generic_topic_parsing,
    image_extraction,
)


class FunkeParser(ParserProxy):


    class V1(BaseParser):
        VALID_UNTIL = datetime.date(2025, 8, 24)
        _author_substitution_pattern: Pattern[str] = re.compile(
            'FUNKE Mediengruppe|.*dpa(:|-infocom).*|^red$')
        _paragraph_selector = XPath(
            "//div[@class='article-body']//p[not(not(text()) or @rel='author' or em[@class='print'] or @class)]"
            )
        _summary_selector = XPath(
            "//div[@class='article-body']/p[contains(@class, 'font-sans')]")
        _subheadline_selector = XPath(
            "//div[@class='article-body']//h3[not(contains(text(), 'Alle Artikel der Serie') or contains(text(), 'Mehr zum Thema') or contains(text(), 'weitere Videos') or contains(text(), 'Auch interessant') or contains(text(), 'Weitere News') or @class)]"
            )
        _topics_selector = XPath(
            "//div[@class='not-prose  mb-4 mx-5 font-sans']/ul/li")
        _image_selector = XPath("//img[not(contains(@class, 'rounded-full'))]")

        @attribute
        def body(self) -> Optional[ArticleBody]:
            return extract_article_body_with_selector(
                self._paragraph_selector, self._subheadline_selector, self.html
            )

        @attribute
        def title(self) -> Optional[str]:
            for xpath_expr in [
                "//meta[@property='og:title']/@content",
                "//meta[@name='title']/@content",
                "//h1[contains(@class, 'headline')]//text()",
                "//h1[contains(@class, 'title')]//text()",
                "//h1//text()"
            ]:
                result = self.html.xpath(xpath_expr)
                if result:
                    text = "".join([str(t).strip() for t in result if str(t).strip()])
                    if text:
                        return text
            return None

        @attribute
        def topics(self) -> List[str]:
            return generic_topic_parsing(self._topics_selector, self.html)

        @attribute
        def authors(self) -> List[str]:
            author_selector = XPath("//*[@rel='author']")
            return generic_author_parsing(author_selector, self._author_substitution_pattern, self.html)

        @attribute
        def publishing_date(self) -> Optional[datetime.datetime]:
            date_selector = XPath("//meta[@property='article:published_time']/@content | //time/@datetime")
            return generic_date_parsing(date_selector, self.html)

        @attribute
        def images(self) -> List[Image]:
            return image_extraction(self._image_selector, self.html)


    class V1_1(V1):
        VALID_UNTIL = datetime.date(2025, 10, 22)
        _paragraph_selector = XPath(
            "//div[contains(@class,'article-body')]/p[contains(@class,'expressive-copy-lg-body') and not(contains(text(), '>>')) and string-length(text()) > 10]|//div[contains(@class,'article-body')]//ul/li[string-length(text())>10 and not(a or article)]"
            )
        _subheadline_selector = XPath(
            "//div[contains(@class,'article-body')]//h3[not(contains(text(), 'Alle Artikel der Serie') or contains(text(), 'Mehr zum Thema') or contains(text(), 'weitere Videos') or contains(text(), 'Auch interessant') or contains(text(), 'Weitere News') or not(contains(@class, 'expressive-heading-xl')) or following-sibling::*[1][self::ul])]"
            )
        _summary_selector = XPath(
            "//div[contains(@class, 'expressive-copy-lg')]")
        _image_selector = XPath(
            "//img[contains(@class, 'lg:aspect-[16/9]') or not(contains(@class, 'aspect-[1/1]'))] | //figure/picture"
            )


    class V1_2(V1_1):
        _topics_selector = XPath(
            "//a[@data-track-v2-parentlabel='Mehr lesen über'] ")
