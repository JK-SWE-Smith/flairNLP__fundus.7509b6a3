from datetime import datetime
from typing import List, Optional

from lxml.cssselect import CSSSelector
from lxml.etree import XPath

from fundus.parser import (
    ArticleBody,
    BaseParser,
    Image,
    ParserProxy,
    attribute,
    utility,
)
from fundus.parser.utility import image_extraction


from datetime import datetime
from typing import List, Optional

from lxml.cssselect import CSSSelector
from lxml.etree import XPath

from fundus.parser import (
    ArticleBody,
    BaseParser,
    Image,
    ParserProxy,
    attribute,
    utility,
)
from fundus.parser.utility import image_extraction


class KrautreporterParser(ParserProxy):


    class V1(BaseParser):
        _bloat_pattern: str = (
            '^Redaktion:|^Dieser Artikel ist eine Übersetzung|^Übersetzung:|^Recherche:|^Schlussredaktion:'
            )
        _summary_selector = CSSSelector("p[data-test='article-teaser']")
        _subheadline_selector = CSSSelector('div.article-markdown > h2')
        _paragraph_selector = XPath(
            f"//div[contains(@class, 'article-markdown')] /p[not(re:test(string(), '{_bloat_pattern}'))]"
            , namespaces={'re': 'http://exslt.org/regular-expressions'})
        _topic_selector = XPath(
            "string(//div[contains(@class, 'article-headers') and contains(@class, 'topic')])"
            )

        @attribute
        def title(self) ->Optional[str]:
            """TODO: Implement this function"""
            # Try to get title from title tag
            title_xpath = XPath("//title")
            result = title_xpath(self._html)
            if result:
                return result[0].text_content().strip()
            # Try h1
            h1_xpath = XPath("//h1")
            result = h1_xpath(self._html)
            if result:
                return result[0].text_content().strip()
            return None

        @attribute
        def body(self) ->Optional[ArticleBody]:
            """TODO: Implement this function"""
            paragraphs = self._paragraph_selector(self._html)
            subheadlines = self._subheadline_selector(self._html)
            
            paragraph_texts = [p.text_content() for p in paragraphs]
            subheadline_texts = [s.text_content() for s in subheadlines]
            
            return ArticleBody(paragraphs=paragraph_texts, subheadlines=subheadline_texts)

        @attribute
        def authors(self) ->List[str]:
            """TODO: Implement this function"""
            # Try meta author
            author_xpath = XPath("//meta[@name='author']/@content")
            result = author_xpath(self._html)
            if result:
                return [result[0]]
            # Try Open Graph author
            og_author_xpath = XPath("//meta[@property='article:author']/@content")
            result = og_author_xpath(self._html)
            if result:
                return [result[0]]
            return []

        @attribute
        def publishing_date(self) ->Optional[datetime]:
            """TODO: Implement this function"""
            # Try meta published time
            date_xpath = XPath("//meta[@property='article:published_time']/@content")
            result = date_xpath(self._html)
            if result:
                try:
                    return datetime.fromisoformat(result[0])
                except (ValueError, TypeError):
                    pass
            return None

        @attribute
        def topics(self) ->List[str]:
            """TODO: Implement this function"""
            topic = self._topic_selector(self._html)
            if topic:
                return [topic.strip()]
            return []

        @attribute
        def images(self) ->List[Image]:
            """TODO: Implement this function"""
            return image_extraction(self._html)
