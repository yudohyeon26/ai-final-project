import config
import main


def test_정상_주문_데이터_유지():
    설정 = config.DOMAINS["배달주문"]
    행들 = [{"날짜": "2026-03-15", "음식종류": "피자", "금액": "11304"}]

    남김, 버림 = main.정제(행들, 설정)

    assert 남김 == [("2026-03-15", "피자", 11304)]
    assert sum(버림.values()) == 0
