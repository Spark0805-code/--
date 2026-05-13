from flask import Flask, render_template, request, redirect
from pymongo import MongoClient
from flask import Flask, render_template, request, redirect, url_for, session
import pymongo
from pymongo.server_api import ServerApi
from datetime import datetime
from bson.objectid import ObjectId
import os

uri = "mongodb+srv://Spark:180805@cluster0.b2usebv.mongodb.net/?appName=Cluster0"

app = Flask(__name__)
app.secret_key = 'djoijoajfoejoaiejojofeje'  # 用於 session 加密

client = pymongo.MongoClient(uri, server_api=ServerApi('1'))
db = client['mydatabase']
orders_col = db['orders']

@app.route("/")
def index_page():
    return render_template("index.html")

# 模擬的商品資料庫 (之後可換成 MongoDB)
products = [
    {"id": 1, "name": "AUTHENT賦活乳霜 A", "price": 36000, "img": "us_a.jpg", "category": "AUTHENT", "desc": "專屬豐盈凝膠乳化技術，把精華油製成油性凝膠再乳化，使質地更為豐盈均勻好滲透"},
    {"id": 2, "name": "AUTHENT 賦活護膚液", "price": 23000, "img": "us_b.jpg", "category": "AUTHENT", "desc": "添加頂尖科研成分，將花楸果精華、茴香種子精華、油溶性西洋實櫻種子精華，深層修護肌底煥發新生。"},
    {"id": 3, "name": "AUTHENT 賦活頸部精華液", "price": 12000, "img": "us_c.jpg", "category": "AUTHENT", "desc": "集日本頂尖技術、獨家研發極致奢華成分之大成。"},
    {"id": 4, "name": "AUTHENT 賦活面膜 Ⅱ", "price": 1800, "img": "us_d.jpg", "category": "AUTHENT", "desc": "集日本頂尖技術、獨家研發極致奢華成分之大成。"},
    {"id": 5, "name": "EMBELLIR 護膚液 A", "price": 9600, "img": "us_e.jpg", "category": "EMBELLIR", "desc": "萃自黑芝、赤芝的雙效靈芝精華,能徹底優化肌膚,效力深透衰退的肌膚,使肌膚散發青春光彩！"},
    {"id": 6, "name": "EMBELLIR 底乳 A", "price": 3300, "img": "us_f.jpg", "category": "EMBELLIR", "desc": "修飾細紋、毛孔等肌膚困擾，並提升後續底粧粧效的粧前乳"},
    {"id": 7, "name": "EMBELLIR 眼霜 A", "price": 7500, "img": "us_g.jpg", "category": "EMBELLIR", "desc": "多重層水潤乳化技術層層釋放潤澤，實現豐盈卓絕的保濕滋養，提升肌膚水潤度、徹底鎖住水分、提升濃郁滋潤功效"},
    {"id": 8, "name": "EMBELLIR 精華液 A", "price": 9600, "img": "us_h.jpg", "category": "EMBELLIR", "desc": "多重層水潤乳化技術層層釋放潤澤，實現豐盈卓絕的保濕滋養，提升肌膚水潤度、徹底鎖住水分、提升濃郁滋潤功效"},
    {"id": 9, "name": "EMBELLIR 洗顏霜 A", "price": 3800, "img": "us_i.jpg", "category": "EMBELLIR", "desc": "多重層水潤乳化技術層層釋放潤澤，實現豐盈卓絕的保濕滋養，提升肌膚水潤度、徹底鎖住水分、提升濃郁滋潤功效"},
    {"id": 10, "name": "EMBELLIR 日間修護霜AK", "price": 11000, "img": "us_j.jpg", "category": "EMBELLIR", "desc": "多重層水潤乳化技術層層釋放潤澤，實現豐盈卓絕的保濕滋養，提升肌膚水潤度、徹底鎖住水分、提升濃郁滋潤功效"},
    {"id": 11, "name": "EMBELLIR 晚霜 A", "price": 11000, "img": "us_k.jpg", "category": "EMBELLIR", "desc": "多重層水潤乳化技術層層釋放潤澤，實現豐盈卓絕的保濕滋養，提升肌膚水潤度、徹底鎖住水分、提升濃郁滋潤功效"},
    {"id": 12, "name": "EMBELLIR 潔面按摩霜 A", "price": 6500, "img": "us_l.jpg", "category": "EMBELLIR", "desc": "多重層水潤乳化技術層層釋放潤澤，實現豐盈卓絕的保濕滋養，提升肌膚水潤度、徹底鎖住水分、提升濃郁滋潤功效"},
    {"id": 13, "name": "EMBELLIR 兩用粉餅 A", "price": 4200, "img": "us_m.jpg", "category": "EMBELLIR", "desc": "質地保濕的粉餅，帶給肌膚水潤彈力感，全年皆可用的兩用粉餅"},
    {"id": 14, "name": "EMBELLIR 底霜 A", "price": 3300, "img": "us_n.jpg", "category": "EMBELLIR", "desc": "修飾細紋、毛孔等肌膚困擾，並提升後續底粧粧效的粧前乳"},
    {"id": 15, "name": "ILLUNEIGE 潔面按摩霜 C", "price": 4100, "img": "us_p.jpg", "category": "ILLUNEIGE", "desc": "富含可溶性膠原蛋白、彈性蛋白、玻尿酸等多重彈潤配方"},
    {"id": 16, "name": "ILLUNEIGE 洗顏霜 C", "price": 2900, "img": "us_q.jpg", "category": "ILLUNEIGE", "desc": "富含可溶性膠原蛋白、彈性蛋白、玻尿酸等多重彈潤配方"},
    {"id": 17, "name": "ILLUNEIGE 護膚液 C", "price": 3900, "img": "us_r.jpg", "category": "ILLUNEIGE", "desc": "富含可溶性膠原蛋白、彈性蛋白、玻尿酸等多重彈潤配方"},
    {"id": 18, "name": "ILLUNEIGE 乳液 C", "price": 3600, "img": "us_s.jpg", "category": "ILLUNEIGE", "desc": "富含可溶性膠原蛋白、彈性蛋白、玻尿酸等多重彈潤配方"},
    {"id": 19, "name": "ILLUNEIGE 晚霜 C", "price": 4500, "img": "us_t.jpg", "category": "ILLUNEIGE", "desc": "富含可溶性膠原蛋白、彈性蛋白、玻尿酸等多重彈潤配方"},
    {"id": 20, "name": "FAIRLUCENT 底乳B", "price": 1300, "img": "us_u.jpg", "category": "FAIRLUCENT", "desc": "幫助均勻膚色、提亮修飾暗沉，打造更乾淨細緻的底粧感"},
    {"id": 21, "name": "FAIRLUCENT 底霜", "price": 1300, "img": "us_v.jpg", "category": "FAIRLUCENT", "desc": "幫助均勻膚色、提亮修飾暗沉，打造更乾淨細緻的底粧感"},
    {"id": 22, "name": "FAIRLUCENT 角質亮膚液", "price": 1700, "img": "us_w.jpg", "category": "FAIRLUCENT", "desc": "幫助均勻膚色、提亮修飾暗沉，打造更乾淨細緻的底粧感"},
    {"id": 23, "name": "FAIRLUCENT 美白精華液", "price": 3400, "img": "us_x.jpg", "category": "FAIRLUCENT", "desc": "幫助均勻膚色、提亮修飾暗沉，打造更乾淨細緻的底粧感"},
    {"id": 24, "name": "FAIRLUCENT 美白修護日霜", "price": 2200, "img": "us_y.jpg", "category": "FAIRLUCENT", "desc": "幫助均勻膚色、提亮修飾暗沉，打造更乾淨細緻的底粧感"},
    {"id": 25, "name": "FAIRLUCENT 美白精華面膜", "price": 2300, "img": "us_z.jpg", "category": "FAIRLUCENT", "desc": "結合水潤化粧水及緊鎖潤澤的乳液功能的美白護膚液"},
    {"id": 26, "name": "FAIRLUCENT 護膚液 A", "price": 2500, "img": "us_aa.jpg", "category": "FAIRLUCENT", "desc": "洗淨肌膚同時兼具美白效果的洗顏霜"},
    {"id": 27, "name": "FAIRLUCENT 洗顏霜 A", "price": 2200, "img": "us_ab.jpg", "category": "FAIRLUCENT", "desc": "卸粧、按摩功能兼具的美白潔面按摩霜"},
    {"id": 28, "name": "FAIRLUCENT 潔面按摩霜 A", "price": 2200, "img": "us_ac.jpg", "category": "FAIRLUCENT", "desc": "幫助均勻膚色、提亮修飾暗沉，打造更乾淨細緻的底粧感"},
    {"id": 29, "name": "FAIRLUCENT 晚霜 A", "price": 2400, "img": "us_ad.jpg", "category": "FAIRLUCENT", "desc": "在夜晚守護肌膚潤則兼具美白功效的晚霜"},
    {"id": 30, "name": "FAIRLUCENT 亮膚皂", "price": 1200, "img": "us_ae.jpg", "category": "FAIRLUCENT", "desc": "洗去老舊角質與皮脂，讓肌膚變的更加滑嫩有透明感的亮膚皂"},
    {"id": 31, "name": "TK 洗顏霜 ", "price": 1000, "img": "us_af.jpg", "category": "TK", "desc": "梔子花精華SP幫助調理角質、紋理,使肌膚水潤細緻"},
    {"id": 32, "name": "TK 潔面霜 ", "price": 1000, "img": "us_ag.jpg", "category": "TK", "desc": "梔子花精華SP幫助調理角質、紋理,使肌膚水潤細緻"},
    {"id": 33, "name": "TK 按摩霜 ", "price": 1200, "img": "us_ah.jpg", "category": "TK", "desc": "梔子花精華SP幫助調理角質、紋理,使肌膚水潤細緻"},
    {"id": 34, "name": "TK 護膚液 ", "price": 1200, "img": "us_ai.jpg", "category": "TK", "desc": "梔子花精華SP幫助調理角質、紋理,使肌膚水潤細緻"},
    {"id": 35, "name": "TK 乳液 ", "price": 1200, "img": "us_aj.jpg", "category": "TK", "desc": "梔子花精華SP幫助調理角質、紋理,使肌膚水潤細緻"},
    {"id": 36, "name": "TK 營養霜 ", "price": 1500, "img": "us_ak.jpg", "category": "TK", "desc": "梔子花精華SP幫助調理角質、紋理,使肌膚水潤細緻"},
    {"id": 37, "name": "TK 唇釉 ", "price": 1100, "img": "us_al.jpg", "category": "TK", "desc": "獨家搪瓷服貼配方，維持雙唇高級光澤感"},
    {"id": 38, "name": "TK 蜜粉 ", "price": 1100, "img": "us_am.jpg", "category": "TK", "desc": "獨家米澱粉粉末維持粧容清爽不油膩"},
    {"id": 39, "name": "TK 自動唇膏 A ", "price": 1000, "img": "us_an.jpg", "category": "TK", "desc": "專利one-touch設計,輕鬆單手補粧"},
    {"id": 40, "name": "COLAX 精華眼霜C", "price": 3200, "img": "us_ao.jpg", "category": "COLAX", "desc": " "},
    {"id": 41, "name": "COLAX 美容液C", "price": 4500, "img": "us_ap.jpg", "category": "COLAX", "desc": "新成分3D建構膠原蛋白,增強肌膚組建力"}, 
    {"id": 42, "name": "BEAUNESS 精華面膜 A(180mL*5片)", "price": 1200, "img": "us_aq.jpg", "category": "BEAUNESS", "desc": "另添加甘草酸二鉀（有効成分）"},
    {"id": 43, "name": "BEAUNESS 化粧水 A", "price": 2200, "img": "us_ar.jpg", "category": "BEAUNESS", "desc": "添加獨家研發健康素肌精華"},
    {"id": 44, "name": "BEAUNESS 隨身噴霧A", "price": 1000, "img": "us_as.jpg", "category": "BEAUNESS", "desc": "添加植物精華與溫泉礦物製作的健康素肌精華"},
    {"id": 45, "name": "JUPIER 多用亮彩霜", "price": 2200, "img": "us_at.jpg", "category": "JUPIER", "desc": "打造水漾寶石感粧容"},
    {"id": 46, "name": "JUPIER 自動唇膏G", "price": 3200, "img": "us_au.jpg", "category": "JUPIER", "desc": "方便攜帶，單手推即可上粧的自動唇膏"},
    {"id": 47, "name": "JUPIER 眉筆", "price": 3200, "img": "us_av.jpg", "category": "JUPIER", "desc": "扁狀筆尖，調整粗細畫法超便利的眉筆"}, 
    {"id": 48, "name": "JUPIER 眼唇卸粧液", "price": 3200, "img": "us_aw.jpg", "category": "JUPIER", "desc": "溫柔卸除敏感的眼唇粧"},
    {"id": 49, "name": "JUPIER 粉底液A", "price": 3200, "img": "us_ax.jpg", "category": "JUPIER", "desc": "如美容液般的潤澤質地，打造絲緞般美肌，全年皆可用的粉底液"},
    {"id": 50, "name": "JUPIER 滋潤底霜A", "price": 3200, "img": "us_ay.jpg", "category": "JUPIER", "desc": "打造平亮肌膚，讓底粧更加服貼，提升粧效的粧前底"},
    {"id": 51, "name": "JUPIER 清爽底霜A", "price": 3200, "img": "us_az.jpg", "category": "JUPIER", "desc": "打造平亮肌膚，讓底粧更加服貼，提升粧效的粧前底"},
    {"id": 52, "name": "JUPIER 兩用粉餅 AN", "price": 3200, "img": "us_ba.jpg", "category": "JUPIER", "desc": "打造絲緞般柔滑明亮美肌，全年皆可用的兩用粉餅"},
    {"id": 53, "name": "JUPIER 蜜粉 A", "price": 3200, "img": "us_bb.jpg", "category": "JUPIER", "desc": "輕巧蓬鬆的粉質，打造細緻明亮美肌的蜜粉"},
    {"id": 54, "name": "crowa 潤絲精", "price": 1000, "img": "us_bc.jpg", "category": "crowa", "desc": "打造水漾寶石感粧容的亮彩蜜粉"},
    {"id": 55, "name": "crowa 護髮液", "price": 1000, "img": "us_bd.jpg", "category": "crowa", "desc": "打造水漾寶石感粧容的亮彩蜜粉"},
    {"id": 56, "name": "crowa 洗髮精", "price": 1000, "img": "us_be.jpg", "category": "crowa", "desc": "打造水漾寶石感粧容的亮彩蜜粉"},
    {"id": 57, "name": "HAIR 養髮洗髮精 SV", "price": 800, "img": "us_bf.jpg", "category": "養髮SV系列", "desc": ""},
    {"id": 58, "name": "HAIR 養髮滋養液 SV", "price": 1800, "img": "us_bg.jpg", "category": "養髮SV系列", "desc": ""},
    {"id": 59, "name": "藍莓膠囊食品 A", "price": 2200, "img": "us_bh.jpg", "category": "其他", "desc": "添加藍莓精華萃取、金盞花精華、余甘子等晶亮成分"},
    {"id": 60, "name": "HERB MASK A 靈草精華面膜", "price": 2200, "img": "us_bi.jpg", "category": "其他", "desc": "去除皮膚各個角落的老廢角質，使肌膚不暗沉、光滑明亮的水洗式面膜"},
    {"id": 61, "name": "MENARD溫感面膜", "price": 700, "img": "us_bj.jpg", "category": "其他", "desc": "搭配MENARD美容法使用,為居家保養做沙龍級升級"},
    {"id": 62, "name": "手部精華乳", "price": 800, "img": "us_bk.jpg", "category": "其他", "desc": "與日本名門名古屋大學合作，獨家研發「防護屏障米萃精華"},
    {"id": 63, "name": "靈芝烏龍茶", "price": 1200, "img": "us_bl.jpg", "category": "其他", "desc": "雙靈芝精華搭配頂級烏龍茶，有益身體健康的美味茶品"},
    {"id": 64, "name": "膠原蛋白飲品", "price": 1700, "img": "us_bm.jpg", "category": "其他", "desc": "含優質小分子膠原蛋白、大本山葡萄精華、歐洲李精華等多重有效成分"},
    {"id": 65, "name": "整肌化粧水", "price": 1000, "img": "us_bn.jpg", "category": "其他", "desc": "清涼質地帶給肌膚涼爽使用感，保持肌膚清爽水潤的化粧水"},
    {"id": 66, "name": "靈芝膠囊食品", "price": 4000, "img": "us_bo.jpg", "category": "其他", "desc": "調整身體正常機能，更是預防文明病的營養輔助食品"},
    {"id": 67, "name": "紫色野菜汁", "price": 2500, "img": "us_bp.jpg", "category": "其他", "desc": "輕鬆攝取多酚及膳食纖維，味道濃醇的保健飲品(每罐含膳食纖維7.7g）"},
    {"id": 68, "name": "整潔液", "price": 1400, "img": "us_bq.jpg", "category": "其他", "desc": "在潔面與按摩後使用的溫和清潔型化粧水，也可用於卸除重點彩粧。"},
    {"id": 69, "name": "自動護唇膏C", "price": 800, "img": "us_br.jpg", "category": "其他", "desc": "防止唇部乾荒、凍裂，使唇部更加水潤光澤的護唇膏"},
    {"id": 70, "name": "整肌保濕露", "price": 1000, "img": "us_bs.jpg", "category": "其他", "desc": "質地保濕、滋潤的化粧水"},
    {"id": 71, "name": "京雅和風香皂", "price": 700, "img": "us_bt.jpg", "category": "其他", "desc": "含櫻花、藤花兩種香味。添加蠶絲精華，洗後滋潤不緊繃"},
    {"id": 72, "name": "蠶絲香浴乳", "price": 800, "img": "us_bu.jpg", "category": "其他", "desc": "添加蠶絲保濕成分，以綿密泡沫，洗出滋潤水感肌"},
    {"id": 73, "name": "專用眼膜片", "price": 200, "img": "us_bv.jpg", "category": "其他", "desc": ""},
    {"id": 74, "name": "化粧水專用面膜", "price": 400, "img": "us_bw.jpg", "category": "其他", "desc": ""},
    {"id": 75, "name": "海泥面膜", "price": 1000, "img": "us_bx.jpg", "category": "其他", "desc": "除去肌膚毛孔中深層污垢和老舊廢物，讓肌膚更加光滑明亮"},
    {"id": 76, "name": "SERUM E 維他命E美容液01", "price": 2200, "img": "us_by.jpg", "category": "其他", "desc": "培育健康肌膚的美容液"},
    {"id": 77, "name": "UV防曬霜", "price": 1000, "img": "us_bz.jpg", "category": "其他", "desc": "SPF50、PA+++，具防水抗汗功效的戶外防曬霜"},
    {"id": 78, "name": "LISCIARE 營養霜A", "price": 2200, "img": "us_ca.jpg", "category": "LISCIARE", "desc": ""},
    {"id": 79, "name": "LISCIARE 乳液A", "price": 2000, "img": "us_cb.jpg", "category": "LISCIARE", "desc": ""},
    {"id": 80, "name": "LISCIARE 護膚液A", "price": 2000, "img": "us_cc.jpg", "category": "LISCIARE", "desc": ""},
    {"id": 81, "name": "LISCIARE 按摩霜A", "price": 2000, "img": "us_cd.jpg", "category": "LISCIARE", "desc": ""},
    {"id": 82, "name": "LISCIARE 潔面霜A", "price": 1800, "img": "us_ce.jpg", "category": "LISCIARE", "desc": ""},
    {"id": 83, "name": "LISCIARE 洗顏霜A", "price": 1800, "img": "us_cf.jpg", "category": "LISCIARE", "desc": ""},
]

@app.route("/shop", methods=["GET", "POST"])
def shop_page():
    name = request.args.get("username") or request.form.get("username")
    search_query = request.args.get("search", "")
    category_filter = request.args.get("cat", "") # 取得網址列的分類參數

    # 開始過濾邏輯
    filtered_products = products

    # 如果有搜尋文字，先過濾搜尋
    if search_query:
        filtered_products = [p for p in filtered_products if search_query.lower() in p['name'].lower()]
    
    # 如果有選擇分類，再過濾分類
    if category_filter and category_filter != "全部商品":
        filtered_products = [p for p in filtered_products if p['category'] == category_filter]
    name = request.form.get("username") or request.args.get("username")
    
    if name:
        session['username'] = name # 把名字存進 session
    else:
        name = session.get('username', '訪客') # 如果都沒拿到，就叫訪客

    search_query = request.args.get("search", "")
    category_filter = request.args.get("cat", "")

    # ... (後面的過濾邏輯保持不變) ...
    return render_template("shop.html", user_name=name, products=filtered_products)


@app.route("/product/<int:product_id>")
def product_detail(product_id):
    # 根據 ID 找到該商品
    product = next((p for p in products if p['id'] == product_id), None)
    return render_template("detail.html", product=product)

@app.route("/add_to_cart/<int:product_id>")
def add_to_cart(product_id):
    # 如果 session 裡還沒有 cart，就建立一個空的 list
    if 'cart' not in session:
        session['cart'] = []
    
    # 將商品 ID 加入購物車 (為了簡單，我們先存 ID)
    cart = session['cart']
    cart.append(product_id)
    session['cart'] = cart # 重新儲存 session
    
    return redirect(request.referrer) # 重新導向回原頁面

@app.route("/cart")
def view_cart(): # 這裡必須跟上面的 @ 對齊，不能縮排
    cart_ids = session.get('cart', [])
    user_cart_items = []
    
    for c_id in cart_ids:
        item = next((p for p in products if p['id'] == c_id), None)
        if item:
            user_cart_items.append(item)
            
    return render_template("cart.html", cart_items=user_cart_items)
@app.route("/remove_from_cart/<int:index>")
def remove_from_cart(index):
    if 'cart' in session:
        cart = session['cart']
        # 根據索引位置刪除商品
        if 0 <= index < len(cart):
            cart.pop(index)
            session['cart'] = cart # 重新儲存
            
    return redirect(url_for('view_cart')) # 刪完回到購物車頁面
@app.route("/checkout")
def checkout():
    name = session.get('username')
    if not name or name == "訪客":
        return "<script>alert('請先輸入姓名！'); window.location.href='/';</script>"
    
    cart_ids = session.get('cart', [])
    if not cart_ids:
        return "<script>alert('購物車是空的！'); window.location.href='/shop';</script>"

    # 1. 整理並存入資料庫
    user_cart_items = [p['name'] for p in products if p['id'] in cart_ids]
    order_data = {
        "user": name,
        "items_list": user_cart_items,
        "total_price": sum(p['price'] for p in products if p['id'] in cart_ids),
        "time": datetime.now(),
        "status": "待處理"
    }
    orders_col.insert_one(order_data)
    
    # 2. 清空購物車 (清一次就夠了)
    session.pop('cart', None)
    
    # 3. 顯示感謝頁面 (這會是程式最後的終點)
    return f"<h1>感謝購買！訂單已傳送給美金店。</h1><a href='/shop'>回到商店</a>"

# 狀態 1：按「已向總公司訂貨」
@app.route("/order_placed/<order_id>")
def order_placed(order_id):
    orders_col.update_one({"_id": ObjectId(order_id)}, {"$set": {"status": "已訂購"}})
    return redirect(url_for('admin_page'))

# 狀態 2：按「完成訂單」並從資料庫移除
@app.route("/complete_order/<order_id>")
def complete_order(order_id):
    orders_col.delete_one({"_id": ObjectId(order_id)})
    return redirect(url_for('admin_page'))
@app.route("/admin")
def admin_page():
    if session.get('username') != "美金":
        return redirect(url_for('shop_page'))

    # ❌ 錯誤寫法：all_orders = list(orders_col.find.sort("time", -1))
    # ✅ 正確寫法：find 後面一定要有 ()
# 把 find() 抓到的東西先排序，再轉換成 list
    all_orders = list(orders_col.find().sort("time", -1))
    
    return render_template("admin.html", orders=all_orders)


if __name__ == "__main__":
    # 這裡的邏輯是：如果伺服器有給 PORT 就用伺服器的，沒有就用 3000
    port = int(os.environ.get("PORT", 3000))
    app.run(host='0.0.0.0', port=port)