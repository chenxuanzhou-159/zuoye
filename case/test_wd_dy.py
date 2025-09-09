import json
import os
import requests

from conftest import handers_Id
from utils.md5 import md5jm
class TestWDDY():
    findHotMovieList=None
    findRegionList=None
    findRecommendCinemas=None
    findMovieSchedule=None
    def test_01(self,handers_Id):
        url = os.getenv("url") + os.getenv("findSeenMovie")
        r = requests.get(url,headers=handers_Id).json()
        print("查询看过的电影",json.dumps(r,indent=4,ensure_ascii=False))
        assert r.get("message")=="无看过的电影"
    def test_02(self,handers_Id):
        url = os.getenv("url") + os.getenv("findMyMovieTicket")
        r = requests.get(url, headers=handers_Id).json()
        print("我的电影票", json.dumps(r, indent=4, ensure_ascii=False))
    def test_03(self,handers_Id):
        url = os.getenv("url") + os.getenv("findHotMovieList")
        body={
            "page":1,
            "count":8
        }
        r = requests.get(url,params=body,headers=handers_Id).json()
        print("查询热门电影列表", json.dumps(r, indent=4, ensure_ascii=False))
        TestWDDY.findHotMovieList=r["result"][5]["movieId"]
        print(TestWDDY.findHotMovieList)
    def test_04(self, handers_Id):
        url = os.getenv("url") + os.getenv("findRegionList")
        r = requests.get(url).json()
        print("查询区域列表", json.dumps(r, indent=4, ensure_ascii=False))
        TestWDDY.findRegionList = r["result"][1]["regionId"]
    def test_05(self,handers_Id):
        url = os.getenv("url") + os.getenv("findCinemasInfoByRegion")
        body = {
            "movieId":TestWDDY.findHotMovieList,
            "regionId":TestWDDY.findRegionList,
            "page": 1,
            "count": 3
        }
        r = requests.get(url, params=body).json()
        print("根据电影id,区域id 查询播放影院信息", json.dumps(r, indent=4, ensure_ascii=False))

    def test_06(self,handers_Id):
        url = os.getenv("url") + os.getenv("findRecommendCinemas")
        body = {
            "page": 1,
            "count": 8
        }
        r = requests.get(url, params=body,headers=handers_Id).json()
        print("查询推荐影院信息", json.dumps(r, indent=4, ensure_ascii=False))
        TestWDDY.findRecommendCinemas=r["result"][6]["id"]
        print(TestWDDY.findRecommendCinemas)
    def test_7(self,handers_Id):
        url = os.getenv("url") + os.getenv("findMovieSchedule")
        body = {
            "movieId":TestWDDY.findHotMovieList,
            "cinemaId":TestWDDY.findRecommendCinemas
        }
        r = requests.get(url, params=body).json()
        print("根据电影ID和影院ID查询电影排期列表", json.dumps(r, indent=4, ensure_ascii=False))
        TestWDDY.findMovieSchedule=r["result"][0]["id"]
    def test_8(self,handers_Id):
        url = os.getenv("url") + os.getenv("buyMovieTickets")
        c=str(handers_Id.get("userId"))+str(TestWDDY.findMovieSchedule)+"movie"

        body = {
            "scheduleId":TestWDDY.findMovieSchedule,
            "seat":["3-7"],
            "sign":md5jm(c)

        }
        print(md5jm(c))
        r = requests.post(url, json=body,headers=handers_Id).json()
        print("购票下单", json.dumps(r, indent=4, ensure_ascii=False))












