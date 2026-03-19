from datetime import datetime
from typing import List, Optional

import dateparser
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


class PravdaParser(ParserProxy):


    class V1(BaseParser):
        _boilerplate_pattern = (
            '^Читайте також на цю тему:|^Читайте также на эту тему:|^Читайте більше у статті:|^Читайте больше в статье:'
            )
        _paragraph_selector = XPath(
            f"//article[contains(@class,'post')]//p[.//text()[normalize-space() and not(ancestor::em)] and not(re:test(normalize-space(string(.)), '{_boilerplate_pattern}'))] |//article[contains(@class,'post')] //ul /li"
            , namespaces={'re': 'http://exslt.org/regular-expressions'})
        _subheadline_selector = XPath("//article[contains(@class,'post')]//h2")
        _author_selector = XPath(
            "//span[@class='post_news_author']|//p/strong/em")
        _topic_selector = XPath("//div[@class='post_news_tags']/a")
        _date_selector = CSSSelector('div.post_article_author')

        @attribute
        def body(self) ->Optional[ArticleBody]:
            return extract_article_body_with_selector(
                self._paragraph_selector, self._subheadline_selector, self.html
            )

        @attribute
        def title(self) ->Optional[str]:
            title_selector = XPath("//article//h1 | //h1")
            nodes = title_selector(self.html)
            if nodes:
                return generic_nodes_to_text(nodes)
            return None

        @attribute
        def authors(self) ->List[str]:
            return generic_author_parsing(self._author_selector, self.html)

        @attribute
        def publishing_date(self) ->Optional[datetime]:
            return generic_date_parsing(self._date_selector, self.html)

        @attribute
        def topics(self) ->List[str]:
            return generic_topic_parsing(self._topic_selector, self.html)

        @attribute
        def images(self) ->List[Image]:
            return image_extraction(self.html)
