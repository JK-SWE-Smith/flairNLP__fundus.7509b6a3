from datetime import datetime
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


from datetime import datetime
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


class HessenschauParser(ParserProxy):


    class V1(BaseParser):
        _summary_selector = XPath(
            "//p[(@class='copytext__text text__copytext' or contains(@class, 'copytext__paragraph')) and position()=1] /strong"
            )
        _paragraph_selector = XPath(
            "//p[(@class='copytext__text text__copytext' or contains(@class, 'copytext__paragraph')) and not(child::strong and position()=1)] | //ul[contains(@class, 'copytext__paragraph')]/li"
            )
        _subheadline_selector = CSSSelector('h2[class*=head]')

        @attribute
        def body(self) ->Optional[ArticleBody]:
            return extract_article_body_with_selector(
                summary_selector=self._summary_selector,
                paragraph_selector=self._paragraph_selector,
                subheadline_selector=self._subheadline_selector
            )

        @attribute
        def title(self) ->Optional[str]:
            title_elements = self.html.xpath("//h1")
            if title_elements:
                return title_elements[0].text_content().strip()
            return None

        @attribute
        def publishing_date(self) ->Optional[datetime]:
            return generic_date_parsing(self)

        @attribute
        def authors(self) ->List[str]:
            return generic_author_parsing(self)

        @attribute
        def topics(self) ->List[str]:
            return generic_topic_parsing(self)

        @attribute
        def images(self) ->List[Image]:
            return image_extraction(self)
