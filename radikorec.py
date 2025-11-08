import os
import sys
import requests
import subprocess
from subprocess import PIPE
import base64
import json
from datetime import datetime, timedelta
import csv


#月曜日
SCHEDULE_MON = [
    ["230000","233000", "TBS",    "ヘイ！タクシー！",     "かまいたち",                 "かまいたちのヘイ！タクシー！",   "kamaitachi.jpg"],
    ["233000","235900", "TBS",    "ＴＯＫＹＯ_ＳＴＹＬＥ","ダイアン（ユースケ_津田篤宏）","ダイアンのＴＯＫＹＯ ＳＴＹＬＥ","tokyostyle.jpg"]
]
MAX_SCHEDULE_MON = 2

#火曜日
SCHEDULE_TUE = [
    ["010000","020000", "FMT",    "TOKYO_SPEAKEASY",   "ゲストGUEST",                                "TOKYO SPEAKEASY",               "tokyospeakeasy.jpg"],
    ["113000","130000", "LFR",    "ラジオビバリー昼ズ火","東ＭＡＸ、黒沢かずこ",                     "高田文夫のラジオビバリー昼ズ火","vivalytuesday.jpg"],
    ["133000","205500", "FMJ",    "MIDDAY_LOUNGE",     "市川沙耶",                                   "MIDDAY LOUNGE",                 "midday_lounge.jpg"],
    ["200000","205500", "FMT",    "喋るズ銀銀学学",    "橋本直（銀シャリ）_奥田修二（ガクテンソク）","橋本・奥田の銀銀学学",           "gingingakugaku.jpg"],
]
MAX_SCHEDULE_TUE = 4

#水曜日
SCHEDULE_WED = [
    ["010000","020000", "FMT",    "TOKYO_SPEAKEASY",          "ゲストGUEST",        "TOKYO SPEAKEASY",                  "tokyospeakeasy.jpg"],
    ["010000","030000", "TBS",    "カーボーイ",               "爆笑問題",           "JUNK爆笑問題 カーボーイ",          "junkcarboy.jpg"],
    ["030000","043000", "LFR",    "オールナイトニッポン0ZERO","あの",               "あののオールナイトニッポン0(ZERO)","ano.jpg"],
    ["050000","063000", "TBS",    "BRAND-NEW_MORNING",        "大島由香里",         "BRAND-NEW MORNING",                "brandnewmorning.jpg"],
    ["220000","240000", "FMJ",    "GURUGURU",                 "福留光帆_松井ケムリ","GURUGURU",                         "GURUGURU.jpg"],
]
MAX_SCHEDULE_WED = 5

#木曜日		
SCHEDULE_THR = [
    ["010000","020000", "FMT",    "TOKYO_SPEAKEASY",          "ゲストGUEST",                          "TOKYO SPEAKEASY",                      "tokyospeakeasy.jpg"],
    ["010000","013000", "BAYFM78","俺のメモ帳",               "秋山竜二",                             "俺のメモ帳！",                          "orenomemo.jpg"],
    ["030000","043000", "LFR",    "オールナイトニッポン0ZERO","佐久間宣行",                           "佐久間宣行のオールナイトニッポン0(ZERO)","ANN_sakuma.jpg"],
    ["113000","130000", "LFR",    "ラジオビバリー昼ズ木",     "清水ミチコ、ナイツ（塙宣之・土屋伸之）","高田文夫のラジオビバリー昼ズ木",       "vivaly_thursday.jpg"],
    ["200000","205500", "FMT",    "トーキョー・エフエムロヒー","ヒコロヒー",                          "トーキョー・エフエムロヒー",            "f_m_rohii.jpg"]
]
MAX_SCHEDULE_THR = 5

#金曜日
SCHEDULE_FRI = [
    ["010000","020000", "FMT",    "TOKYO_SPEAKEASY",     "ゲストGUEST",                   "TOKYO SPEAKEASY",              "tokyospeakeasy.jpg"],
    ["000000","010000", "TBS",    "ハライチのターン！",  "ハライチ",                      "ハライチのターン！",           "haraichitern.jpg"],
    ["010000","030000", "TBS",    "メガネびいき",        "おぎやはぎ",                    "JUNKおぎやはぎのメガネびいき", "junkogiyahagi.jpg"],
    ["113000","115500", "FMT",    "日向坂櫻坂乃木坂",    "（日向坂46）",                  "日向坂櫻坂乃木坂",             "hitoiki.jpg"],
    ["113000","130000", "LFR",    "ラジオビバリー昼ズ金","高田文夫、松村邦洋、磯山さやか","高田文夫のラジオビバリー昼ズ金","vivalyfriday.jpg"],
    ["190000","193000", "FMT",    "TOOLS_BAR",           "----",                          "TOOLS BAR",                     "TOOLSBAR.jpg"]
]
MAX_SCHEDULE_FRI = 6
 
#土曜日
SCHEDULE_SAT = [
    ["090000","110000", "TBS",    "ちゃきちゃき大放送_1","ナイツ、出水麻衣","土曜ワイドラジオTOKYOナイツのちゃきちゃき大放送","chakichaki.jpg"],
    ["110000","130000", "TBS",    "ちゃきちゃき大放送_2","ナイツ、出水麻衣","土曜ワイドラジオTOKYOナイツのちゃきちゃき大放送","chakichaki.jpg"],
    ["010000","030000", "TBS",    "バナナムーンGOLD",    "バナナマン",                        "JUNKバナナマンのバナナムーンGOLD",           "junkbanana.jpg"],
    ["100000","105000", "FMT",    "SPORTS_BEAT",        "藤木直人、高見侑李",                 "SPORTS_BEAT",                                "SPORTS_BEAT.jpg"],
    ["140000","145500", "FMT",    "福のラジオ",          "福山雅治",                          "福のラジオ",                                 "fukunoradio.jpg"],
    ["180000","183000", "FMT",    "「ほな、また」",      "アイナ・ジ・エンド",                "アイナ・ジ・エンドの「ほな、また」",         "honamata.jpg"],
    ["170000","180000", "BAYFM78","POWERCOUNTDOWN",     "小島嵩弘、山内鈴蘭、でぃばば",       "KEIYOGINKOPOWERCOUNTDOWNREAL",               "countdownreal.jpg"],
    ["170000","180000", "FMJ",    "BIBLIOTHECA",        "山口周、長濱ねる",                   "NTTGroupBIBLIOTHECA～THEWEEKENDLIBRARY～",   "bibliotheca.jpg"],
    ["183000","190000", "TBS",    "あったかタイム",      "田中みな実",                        "ガスワンプレゼンツ田中みな実_あったかタイム","attaka.jpg"],
    ["230000","235500", "FMT",    "やさしい夜遊び",      "桑田佳祐",                          "桑田佳祐のやさしい夜遊び",                   "yoasobi.jpg"],
    ["170000","175500", "FMT",    "そもそもの話",        "川島明（麒麟）",                    "川島明 そもそもの話",                        "somosomo.jpg"],
    ["150000","153000", "LFR",    "さまラジ",            "さまぁ～ず、アシスタント：小山愛理","さまぁ～ずのさまラジ",                       "samaraji.jpg"]
]
MAX_SCHEDULE_SAT = 12

#日曜日
SCHEDULE_SUN = [
    ["100000","115500", "TBS",    "日曜天国",               "安住紳一郎、中澤有美子",    "安住紳一郎の日曜天国",                       "nichiten.jpg"],
    ["150000","155000", "FMT",    "SUNDAY’S_POST",         "小山薫堂、宇賀なつみ",      "日本郵便SUNDAY’S_POST",                     "sundaypost.jpg"],
    ["090000","120000", "LFR",    "サンデーヒットパラダイス","三宅裕司、江口ともみ",     "三宅裕司 サンデーヒットパラダイス",          "sundayhit.jpg"],
    ["140000","145500", "FMT",    "サンデー・ソングブック", "山下達郎",                  "山下達郎の楽天カード サンデー・ソングブック","songbook.jpg"],
    ["130000","150000", "TBS",    "日曜サンデー_1",         "爆笑問題",                  "爆笑問題の日曜サンデー",                     "nichiyosunday.jpg"],
    ["150000","170000", "TBS",    "日曜サンデー_2",         "爆笑問題",                  "爆笑問題の日曜サンデー",                     "nichiyosunday.jpg"],
    ["210000","215500", "FMT",    "ロック大陸漫遊記",       "草野マサムネ",              "SPITZ草野マサムネのロック大陸漫遊記",        "rocktairiku.jpg"],
    ["230000","233000", "TBS",    "風街ラヂオ",             "松本隆、竹内香苗",          "松本隆 風街ラヂオ",                          "kazemachi.jpg"],
    ["190000","200000", "TBS",    "ねごと",                 "川島明、天津飯大郎（天津）","川島明のねごと",                             "negoto.jpg"]
]
MAX_SCHEDULE_SUN = 9

#
#
def alreadyRec( Keyword ):
    print( Keyword )
    with open('data.csv', 'r', encoding='utf-8') as f:
        reader = csv.reader(f)
        for row in reader:
            if Keyword in row:
                return False
    return True

def addRec( Date, Filename, Title ):
    print( Filename )
    with open("data.csv", "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([Date, Filename, Title])

# 結合したいファイルのリスト
filenames__ = ['radikotest_sh.txt', 'radikotest_sh1.txt']

##
url00 = "url='https://radiko.jp/v2/api/ts/playlist.m3u8?station_id="
url01 = "&l=15&ft="
url02 = "&to="
url03 = "'"


def edit_mon(Date,Gappi,MetaDate):
    i=0
    for i in range(MAX_SCHEDULE_MON):
        shelfile=f"radikorec{Date}{SCHEDULE_MON[i][0]}{SCHEDULE_MON[i][2]}.sh"
        if alreadyRec(shelfile) == False:
            continue
        today = datetime.today().strftime('%Y/%m/%d')
        program=f"{SCHEDULE_MON[i][5]}"
        addRec(today, shelfile, program )
        with open(shelfile, 'w', encoding='utf-8') as f:
            with open("radikotest_sh.txt", 'r', encoding='utf-8') as infile:
                f.write(infile.read())
            f.write(f"{url00}{SCHEDULE_MON[i][2]}{url01}{Date}{SCHEDULE_MON[i][0]}{url02}{Date}{SCHEDULE_MON[i][1]}{url03}\n")
            with open("radikotest_sh1.txt", 'r', encoding='utf-8') as infile:
                f.write(infile.read())
            f.write(f"ffmpeg -i sample.m4a -metadata album='{SCHEDULE_MON[i][5]}' -metadata title='{Gappi}{SCHEDULE_MON[i][3]}' -metadata artist='{SCHEDULE_MON[i][4]}' -metadata date={MetaDate} -codec copy -y sample_.m4a\n")
            f.write(f"ffmpeg -i sample_.m4a -i 'sample_p/{SCHEDULE_MON[i][6]}'  -map 0:a -map 1:v -c copy -y -disposition:1 attached_pic {SCHEDULE_MON[i][3]}_{Gappi}{SCHEDULE_MON[i][4]}.m4a\n")
            f.write(f"rm -f sample.m4a\n")
            f.write(f"rm -f sample_.m4a\n")
    return

def edit_tue(Date,Gappi,MetaDate):
    i=0
    for i in range(MAX_SCHEDULE_TUE):
        shelfile=f"radikorec{Date}{SCHEDULE_TUE[i][0]}{SCHEDULE_TUE[i][2]}.sh"
        if alreadyRec(shelfile) == False:
            continue
        today = datetime.today().strftime('%Y/%m/%d')
        program=f"{SCHEDULE_TUE[i][5]}"
        addRec(today, shelfile, program )
        with open(shelfile, 'w', encoding='utf-8') as f:
            with open("radikotest_sh.txt", 'r', encoding='utf-8') as infile:
                f.write(infile.read())
            f.write(f"{url00}{SCHEDULE_TUE[i][2]}{url01}{Date}{SCHEDULE_TUE[i][0]}{url02}{Date}{SCHEDULE_TUE[i][1]}{url03}\n")
            with open("radikotest_sh1.txt", 'r', encoding='utf-8') as infile:
                f.write(infile.read())
            f.write(f"ffmpeg -i sample.m4a -metadata album='{SCHEDULE_TUE[i][5]}' -metadata title='{Gappi}{SCHEDULE_TUE[i][3]}' -metadata artist='{SCHEDULE_TUE[i][4]}' -metadata date={MetaDate} -codec copy -y sample_.m4a\n")
            f.write(f"ffmpeg -i sample_.m4a -i 'sample_p/{SCHEDULE_TUE[i][6]}'  -map 0:a -map 1:v -c copy -y -disposition:1 attached_pic {SCHEDULE_TUE[i][3]}_{Gappi}{SCHEDULE_TUE[i][4]}.m4a\n")
            f.write(f"rm -f sample.m4a\n")
            f.write(f"rm -f sample_.m4a\n")
    return

def edit_wed(Date,Gappi,MetaDate):
    i=0
    for i in range(MAX_SCHEDULE_WED):
        shelfile=f"radikorec{Date}{SCHEDULE_WED[i][0]}{SCHEDULE_WED[i][2]}.sh"
        if alreadyRec(shelfile) == False:
            continue
        today = datetime.today().strftime('%Y/%m/%d')
        program=f"{SCHEDULE_WED[i][5]}"
        addRec(today, shelfile, program )
        with open(shelfile, 'w', encoding='utf-8') as f:
            with open("radikotest_sh.txt", 'r', encoding='utf-8') as infile:
                f.write(infile.read())
            f.write(f"{url00}{SCHEDULE_WED[i][2]}{url01}{Date}{SCHEDULE_WED[i][0]}{url02}{Date}{SCHEDULE_WED[i][1]}{url03}\n")
            with open("radikotest_sh1.txt", 'r', encoding='utf-8') as infile:
                f.write(infile.read())
            f.write(f"ffmpeg -i sample.m4a -metadata album='{SCHEDULE_WED[i][5]}' -metadata title='{Gappi}{SCHEDULE_WED[i][3]}' -metadata artist='{SCHEDULE_WED[i][4]}' -metadata date={MetaDate} -codec copy -y sample_.m4a\n")
            f.write(f"ffmpeg -i sample_.m4a -i 'sample_p/{SCHEDULE_WED[i][6]}'  -map 0:a -map 1:v -c copy -y -disposition:1 attached_pic {SCHEDULE_WED[i][3]}_{Gappi}{SCHEDULE_WED[i][4]}.m4a\n")
            f.write(f"rm -f sample.m4a\n")
            f.write(f"rm -f sample_.m4a\n")
    return

def edit_thr(Date,Gappi,MetaDate):
    i=0
    for i in range(MAX_SCHEDULE_THR):
        shelfile=f"radikorec{Date}{SCHEDULE_THR[i][0]}{SCHEDULE_THR[i][2]}.sh"
        if alreadyRec(shelfile) == False:
            continue
        today = datetime.today().strftime('%Y/%m/%d')
        program=f"{SCHEDULE_THR[i][5]}"
        addRec(today, shelfile, program )
        with open(shelfile, 'w', encoding='utf-8') as f:
            with open("radikotest_sh.txt", 'r', encoding='utf-8') as infile:
                f.write(infile.read())
            f.write(f"{url00}{SCHEDULE_THR[i][2]}{url01}{Date}{SCHEDULE_THR[i][0]}{url02}{Date}{SCHEDULE_THR[i][1]}{url03}\n")
            with open("radikotest_sh1.txt", 'r', encoding='utf-8') as infile:
                f.write(infile.read())
            f.write(f"ffmpeg -i sample.m4a -metadata album='{SCHEDULE_THR[i][5]}' -metadata title='{Gappi}{SCHEDULE_THR[i][3]}' -metadata artist='{SCHEDULE_THR[i][4]}' -metadata date={MetaDate} -codec copy -y sample_.m4a\n")
            f.write(f"ffmpeg -i sample_.m4a -i 'sample_p/{SCHEDULE_THR[i][6]}'  -map 0:a -map 1:v -c copy -y -disposition:1 attached_pic {SCHEDULE_THR[i][3]}_{Gappi}{SCHEDULE_THR[i][4]}.m4a\n")
            f.write(f"rm -f sample.m4a\n")
            f.write(f"rm -f sample_.m4a\n")
    return

def edit_fri(Date,Gappi,MetaDate):
    i=0
    for i in range(MAX_SCHEDULE_FRI):
        shelfile=f"radikorec{Date}{SCHEDULE_FRI[i][0]}{SCHEDULE_FRI[i][2]}.sh"
        if alreadyRec(shelfile) == False:
            continue
        today = datetime.today().strftime('%Y/%m/%d')
        program=f"{SCHEDULE_FRI[i][5]}"
        addRec(today, shelfile, program )
        with open(shelfile, 'w', encoding='utf-8') as f:
            with open("radikotest_sh.txt", 'r', encoding='utf-8') as infile:
                f.write(infile.read())
            f.write(f"{url00}{SCHEDULE_FRI[i][2]}{url01}{Date}{SCHEDULE_FRI[i][0]}{url02}{Date}{SCHEDULE_FRI[i][1]}{url03}\n")
            with open("radikotest_sh1.txt", 'r', encoding='utf-8') as infile:
                f.write(infile.read())
            f.write(f"ffmpeg -i sample.m4a -metadata album='{SCHEDULE_FRI[i][5]}' -metadata title='{Gappi}{SCHEDULE_FRI[i][3]}' -metadata artist='{SCHEDULE_FRI[i][4]}' -metadata date={MetaDate} -codec copy -y sample_.m4a\n")
            f.write(f"ffmpeg -i sample_.m4a -i 'sample_p/{SCHEDULE_FRI[i][6]}'  -map 0:a -map 1:v -c copy -y -disposition:1 attached_pic {SCHEDULE_FRI[i][3]}_{Gappi}{SCHEDULE_FRI[i][4]}.m4a\n")
            f.write(f"rm -f sample.m4a\n")
            f.write(f"rm -f sample_.m4a\n")
    return

def edit_sat(Date,Gappi,MetaDate):
    i=0
    for i in range(MAX_SCHEDULE_SAT):
        shelfile=f"radikorec{Date}{SCHEDULE_SAT[i][0]}{SCHEDULE_SAT[i][2]}.sh"
        if alreadyRec(shelfile) == False:
            continue
        today = datetime.today().strftime('%Y/%m/%d')
        program=f"{SCHEDULE_SAT[i][5]}"
        addRec(today, shelfile, program )
        with open(shelfile, 'w', encoding='utf-8') as f:
            with open("radikotest_sh.txt", 'r', encoding='utf-8') as infile:
                f.write(infile.read())
            f.write(f"{url00}{SCHEDULE_SAT[i][2]}{url01}{Date}{SCHEDULE_SAT[i][0]}{url02}{Date}{SCHEDULE_SAT[i][1]}{url03}\n")
            with open("radikotest_sh1.txt", 'r', encoding='utf-8') as infile:
                f.write(infile.read())
            f.write(f"ffmpeg -i sample.m4a -metadata album='{SCHEDULE_SAT[i][5]}' -metadata title='{Gappi}{SCHEDULE_SAT[i][3]}' -metadata artist='{SCHEDULE_SAT[i][4]}' -metadata date={MetaDate} -codec copy -y sample_.m4a\n")
            f.write(f"ffmpeg -i sample_.m4a -i 'sample_p/{SCHEDULE_SAT[i][6]}'  -map 0:a -map 1:v -c copy -y -disposition:1 attached_pic {SCHEDULE_SAT[i][3]}_{Gappi}{SCHEDULE_SAT[i][4]}.m4a\n")
            f.write(f"rm -f sample.m4a\n")
            f.write(f"rm -f sample_.m4a\n")
    return

def edit_sun(Date,Gappi,MetaDate):
    i=0
    for i in range(MAX_SCHEDULE_SUN):
        shelfile=f"radikorec{Date}{SCHEDULE_SUN[i][0]}{SCHEDULE_SUN[i][2]}.sh"
        if alreadyRec(shelfile) == False:
            continue
        today = datetime.today().strftime('%Y/%m/%d')
        program=f"{SCHEDULE_SUN[i][5]}"
        addRec(today, shelfile, program )
        with open(shelfile, 'w', encoding='utf-8') as f:
            with open("radikotest_sh.txt", 'r', encoding='utf-8') as infile:
                f.write(infile.read())
            f.write(f"{url00}{SCHEDULE_SUN[i][2]}{url01}{Date}{SCHEDULE_SUN[i][0]}{url02}{Date}{SCHEDULE_SUN[i][1]}{url03}\n")
            with open("radikotest_sh1.txt", 'r', encoding='utf-8') as infile:
                f.write(infile.read())
            f.write(f"ffmpeg -i sample.m4a -metadata album='{SCHEDULE_SUN[i][5]}' -metadata title='{Gappi}{SCHEDULE_SUN[i][3]}' -metadata artist='{SCHEDULE_SUN[i][4]}' -metadata date={MetaDate} -codec copy -y sample_.m4a\n")
            f.write(f"ffmpeg -i sample_.m4a -i 'sample_p/{SCHEDULE_SUN[i][6]}'  -map 0:a -map 1:v -c copy -y -disposition:1 attached_pic {SCHEDULE_SUN[i][3]}_{Gappi}{SCHEDULE_SUN[i][4]}.m4a\n")
            f.write(f"rm -f sample.m4a\n")
            f.write(f"rm -f sample_.m4a\n")
    return

#
#
#TBSラジオ	TBS
#文化放送	QRR
#ニッポン放送	LFR
#interfm	INT
#TOKYO FM	FMT
#J-WAVE	    FMJ
#ラジオ日本	 JORF
#bayfm78	BAYFM78
#NACK5	    NACK5
#ＦＭヨコハマ	YFM
#LuckyFM 茨城放送	IBS
#
if __name__=="__main__":
    today = datetime.today()            # 今日の日時
    one_week_ago = today - timedelta(days=7)    # 今日から7日前
    date = one_week_ago.strftime('%Y%m%d')
    #print(date)
    monthday = one_week_ago.strftime('%m_%d')
    #print(monthday)
    gappi = one_week_ago.strftime('%m月%d日')
    #print(gappi)
    metadate = one_week_ago.strftime('%Y/%m/%d')
    #print(metadate)
    
    i=0
    for i in range(7):
        j = i+1
        date__ = today - timedelta(days=j)
        weekday_=date__.weekday()
        date_ = date__.strftime('%Y%m%d')
        gappi = date__.strftime('%m月%d日')
        metadate = date__.strftime('%Y/%m/%d')
        if 0 == weekday_:
            edit_mon( date_,gappi,metadate)
        elif 1 == weekday_:
            edit_tue( date_,gappi,metadate)
        elif 2 == weekday_:
            edit_wed( date_,gappi,metadate)
        elif 3 == weekday_:
            edit_thr( date_,gappi,metadate)
        elif 4 == weekday_:
            edit_fri( date_,gappi,metadate)
        elif 5 == weekday_:
            edit_sat( date_,gappi,metadate)
        else:
            edit_sun( date_,gappi,metadate)

    print("Finish!!")
