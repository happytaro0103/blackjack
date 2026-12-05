# 「さらに学ぶ」記事（カウンティング入門・用語集・よくある間違いと迷信）の本文
# E[lang][ファイル名] = (タイトル, 説明, 本文HTML)。簡体字（zh-Hans）は繁体字から変換する
# HUB_MORE[lang] = 攻略ガイドの目次ページに載せる見出しと、各記事の短い説明
E = {"ja": {}, "en": {}, "es": {}, "zh-Hant": {}, "ko": {}}
HUB_MORE = {}
# SIM[lang] = 記事「賭ける額の決め方を比べる」のやり方の名前と表の見出し（build_pages.py の fill_sim が使う）
SIM = {}
SIM["ja"] = {"names": {"flat": "フラットベット", "martingale": "マーチンゲール法", "parlay": "パーレー法", "dalembert": "ダランベール法", "cocomo": "ココモ法", "1326": "1-3-2-6法", "flat_dealer": "フラットベット（ディーラーと同じ打ち方）"},
             "head": ["やり方", "収支", "増えた", "0になった", "賭けた合計", "減り"]}
SIM["en"] = {'names': {'flat': 'Flat', 'martingale': 'Martingale', 'parlay': 'Paroli', 'dalembert': "D'Alembert", 'cocomo': 'Cocomo', '1326': '1-3-2-6', 'flat_dealer': 'Flat (playing like the dealer)'}, 'head': ['System', 'Net', 'Gained', 'Hit 0', 'Total bet', 'Loss rate']}
SIM["es"] = {'names': {'flat': 'Apuesta fija', 'martingale': 'Martingala', 'parlay': 'Paroli', 'dalembert': "D'Alembert", 'cocomo': 'Cocomo', '1326': '1-3-2-6', 'flat_dealer': 'Apuesta fija (jugando como el crupier)'}, 'head': ['Sistema', 'Neto', 'Ganaron', 'En 0', 'Apostado', 'Pérdida']}
SIM["zh-Hant"] = {'names': {'flat': '平注', 'martingale': '馬丁格爾', 'parlay': '帕羅利', 'dalembert': '達朗貝爾', 'cocomo': '可可摩', '1326': '1-3-2-6', 'flat_dealer': '平注（學莊家打）'}, 'head': ['方法', '收支', '增加', '變成0', '下注總額', '減少率']}
SIM["ko"] = {'names': {'flat': '플랫 베팅', 'martingale': '마틴게일', 'parlay': '파롤리', 'dalembert': '달랑베르', 'cocomo': '코코모', '1326': '1-3-2-6', 'flat_dealer': '플랫 베팅(딜러와 같은 플레이)'}, 'head': ['방법', '수지', '늘어남', '0이 됨', '건 금액 합계', '감소율']}

# ====================================================================== 日本語
HUB_MORE["ja"] = dict(heading="さらに学ぶ", items={
    "card-counting.html": "ハイ・ロー法の数え方とトゥルーカウント、練習方法",
    "glossary.html": "ヒット・ソフト・ピーク・シューなど、よく出てくる用語の意味",
    "myths.html": "インシュランスや「16はスタンド」など、よくある誤解",
    "betting-systems.html": "マーチンゲール法などの賭ける額の決め方を、シミュレーションで比べる"})

E["ja"]["card-counting.html"] = ("カードカウンティング入門（ハイ・ロー法）", "ブラックジャックのカードカウンティングの基本。ハイ・ロー法の数え方、ランニングカウントとトゥルーカウント、練習方法、カジノでの注意点を解説します。", """
<p class="lead">カードカウンティングは、すでに配られたカードを数えて、残りの山札がプレイヤーに有利か不利かを判断する方法です。ここでは最も広く使われている「ハイ・ロー法」の基本を紹介します。</p>

<h2>なぜ山札の有利・不利が変わるのか</h2>
<p>ブラックジャックでは、使ったカードは次に混ぜ直すまで山札に戻りません。そのため、配られたカードによって残りの山札の中身が偏っていきます。</p>
<p>残りの山札に<strong>10・絵札・A</strong>が多いほどプレイヤーに有利です。ブラックジャック（3対2の配当）が出やすくなり、ダブルダウンが成功しやすく、ディーラーも16以下から引いてバーストしやすくなるためです。反対に、<strong>2〜6</strong>が多く残っていると、ディーラーが17以上を作りやすくなり、プレイヤーには不利になります。</p>

<h2>ハイ・ロー法の数え方</h2>
<p>出たカードごとに次の値を足していきます。</p>
<div class="table-wrap"><table>
<tr><th>カード</th><th>値</th></tr>
<tr><td>2・3・4・5・6</td><td>+1</td></tr>
<tr><td>7・8・9</td><td>0</td></tr>
<tr><td>10・J・Q・K・A</td><td>−1</td></tr>
</table></div>
<p>1デッキ（52枚）をすべて数えると、合計はちょうど0になります。混ぜ直してから出たカード全部の合計を<strong>ランニングカウント</strong>と呼びます。</p>
<p>例: 5・K・3・9・A・6 と出たら、+1 −1 +1 0 −1 +1 で、ランニングカウントは <strong>+1</strong> です。</p>

<h2>トゥルーカウント</h2>
<p>同じ+6でも、残りが1デッキのときと5デッキのときでは意味が違います。そこで、ランニングカウントを残りのデッキ数で割った<strong>トゥルーカウント</strong>を使います。</p>
<p>例: ランニングカウントが+6で、残りが3デッキなら、トゥルーカウントは +6 ÷ 3 = <strong>+2</strong> です。トゥルーカウントが高いほど、残りの山札はプレイヤーに有利です。</p>

<h2>カウントの使い道</h2>
<ul>
<li><strong>賭け金の調整</strong>: トゥルーカウントが高いときは賭け金を増やし、低いときは最小にする、というのが基本的な使い方です。</li>
<li><strong>判断の変更（インデックス）</strong>: カウントによって、基本戦略とは違う判断が正解になる場面があります。例えば、トゥルーカウントが+3以上ならインシュランスを取る、などです。まずは基本戦略を完璧にしてから学ぶのがおすすめです。</li>
</ul>

<h2>練習方法</h2>
<ol>
<li><strong>1デッキを数える</strong>: トランプ1組をめくりながら数え、最後に0になるか確かめます。慣れたら2枚ずつめくって、速さを上げていきます。</li>
<li><strong>打ち消し合う組み合わせで覚える</strong>: 「5とK」「3とA」のように+1と−1の組は合わせて0です。組で見ると速く数えられます。</li>
<li><strong>実際の流れの中で数える</strong>: トレーナーの「実戦練習」で、設定の「カウンティング練習」をオンにすると、勝負の終わりにランニングカウントを答え、残りデッキ数とトゥルーカウントも確認できます。</li>
</ol>

<h2>カジノでの注意点</h2>
<ul>
<li>カードカウンティングは違法ではありませんが、多くのカジノでは歓迎されません。気づかれると、プレイを断られたり退店を求められたりすることがあります。</li>
<li>毎回カードを混ぜる機械（連続シャッフル機）では、カウンティングは役に立ちません。</li>
<li>カウンティングで得られる有利さはわずかで、短期的な勝ち負けの波はとても大きくなります。必ず勝てる方法ではありません。</li>
</ul>

<div class="note">当サイトはカウンティングを学習・頭の体操として紹介しています。実際の金銭を賭けるギャンブルを推奨するものではありません。</div>
""")

E["ja"]["glossary.html"] = ("ブラックジャック用語集", "ブラックジャックでよく使う用語の意味をまとめました。ヒット・スタンド・ダブルダウンなどの基本から、ソフトハンド・ピーク・シュー・ペネトレーション・トゥルーカウントまで解説します。", """
<p class="lead">ブラックジャックや基本戦略の解説でよく出てくる用語を、分野ごとにまとめました。</p>

<h2>プレイヤーの行動</h2>
<dl class="glossary">
<dt>ヒット（Hit）</dt><dd>カードをもう1枚引くこと。</dd>
<dt>スタンド（Stand）</dt><dd>カードを引かずに、今の合計で勝負すること。</dd>
<dt>ダブルダウン（Double down）</dt><dd>賭け金を2倍にして、カードを1枚だけ引くこと。</dd>
<dt>スプリット（Split）</dt><dd>最初の2枚が同じ数字のとき、2つの手に分けること。新しい手にも同じ額を賭ける。</dd>
<dt>サレンダー（Surrender）</dt><dd>最初の2枚を見た後に勝負を降り、賭け金の半分を返してもらうこと。</dd>
<dt>インシュランス（Insurance）</dt><dd>ディーラーの見せ札がAのとき、ディーラーのブラックジャックに備えてかける保険。基本戦略では常に「しない」が正解。</dd>
<dt>イーブンマネー（Even money）</dt><dd>自分がブラックジャックでディーラーの見せ札がAのとき、その場で1対1の配当を受け取ること。インシュランスと同じ意味になるため、基本戦略では受けない。</dd>
</dl>

<h2>手札と結果</h2>
<dl class="glossary">
<dt>ブラックジャック（ナチュラル）</dt><dd>最初の2枚がAと10点のカード（10・J・Q・K）の組み合わせ。通常は3対2の配当。</dd>
<dt>バースト（Bust）</dt><dd>合計が21を超えること。その時点で負けになる。</dd>
<dt>プッシュ（Push）</dt><dd>プレイヤーとディーラーの合計が同じで、引き分けになること。</dd>
<dt>ハードハンド</dt><dd>Aを含まない手、またはAを1としてしか数えられない手。<a href="./hard-hands.html">ハードハンドの基本戦略</a></dd>
<dt>ソフトハンド</dt><dd>Aを11と数えてもバーストしない手（例: A+6 = ソフト17）。<a href="./soft-hands.html">ソフトハンドの基本戦略</a></dd>
<dt>ペア</dt><dd>最初の2枚が同じ数字の手。スプリットするかを判断する。<a href="./pairs.html">ペアの基本戦略</a></dd>
<dt>アップカード（見せ札）</dt><dd>ディーラーの表向きのカード。基本戦略はこのカードを見て判断する。</dd>
<dt>ホールカード（伏せ札）</dt><dd>ディーラーの裏向きのカード。</dd>
</dl>

<h2>ルール</h2>
<dl class="glossary">
<dt>S17 / H17</dt><dd>ディーラーがソフト17でスタンドするルールがS17、もう1枚引くルールがH17。<a href="./house-rules.html">ハウスルールで変わる基本戦略</a></dd>
<dt>DAS（Double After Split）</dt><dd>スプリットした後の手でダブルダウンできるルール。</dd>
<dt>レイトサレンダー（LS）</dt><dd>ディーラーがブラックジャックかどうかを確認した後にだけできるサレンダー。</dd>
<dt>ピーク（Peek）</dt><dd>ディーラーの見せ札がAや10点のとき、伏せ札でブラックジャックかどうかを先に確認すること。</dd>
<dt>3対2 / 6対5</dt><dd>ブラックジャックの配当。6対5のテーブルはプレイヤーにかなり不利になる。</dd>
<dt>デッキ</dt><dd>トランプ1組（52枚）。カジノでは4〜8デッキを混ぜて使うことが多い。</dd>
<dt>シュー（Shoe）</dt><dd>複数のデッキを入れてカードを配るための箱。山札そのものを指すこともある。</dd>
<dt>ペネトレーション（カット）</dt><dd>混ぜ直すまでに配る割合。山札の4分の3前後にカットカードを入れることが多い。</dd>
</dl>

<h2>戦略</h2>
<dl class="glossary">
<dt>基本戦略（ベーシックストラテジー）</dt><dd>手札とディーラーの見せ札の組み合わせごとに、数学的に最も損の少ない行動をまとめたもの。<a href="./guide.html">基本戦略とは</a></dd>
<dt>ハウスエッジ</dt><dd>長い目で見たときのカジノ側の取り分の割合。基本戦略を使うと約0.5%前後まで下がるとされる（ルールによって変わる）。</dd>
<dt>ハイ・ロー法</dt><dd>2〜6を+1、7〜9を0、10・絵札・Aを−1として数える、代表的なカウンティングの方法。<a href="./card-counting.html">カードカウンティング入門</a></dd>
<dt>ランニングカウント</dt><dd>混ぜ直してから出たカードの値の合計。</dd>
<dt>トゥルーカウント</dt><dd>ランニングカウントを残りのデッキ数で割った値。高いほどプレイヤーに有利。</dd>
<dt>インデックス</dt><dd>カウントによって基本戦略とは違う判断に切り替える目安の値。</dd>
</dl>
""")

E["ja"]["myths.html"] = ("ブラックジャックのよくある間違いと迷信", "ブラックジャックでよくある間違いと迷信を解説。インシュランスは得か、12〜16は必ずスタンドか、ディーラーと同じ動きでいいのか、賭け方で勝てるのかなどを基本戦略の考え方で説明します。", """
<p class="lead">ブラックジャックには、もっともらしく聞こえるのに実は損をする考え方がたくさんあります。代表的なものを、基本戦略の考え方で整理しました。</p>

<h2>1. 「インシュランスをかけると安心」</h2>
<p><strong>正しくは: インシュランスはかけない。</strong> インシュランスは、ディーラーの伏せ札が10点のカードなら2対1で払われる賭けです。損をしないには伏せ札が10点である確率が3分の1以上必要ですが、複数デッキではおよそ30%しかありません。長い目で見ると必ず損をするため、基本戦略では常に「しない」が正解です。自分がブラックジャックのときのイーブンマネーも同じです。 <a href="./">トレーナー</a>の実戦練習では、設定でインシュランスを「あり」にすると、実際の流れの中で断る練習ができます。</p>

<h2>2. 「12〜16はバーストが怖いからスタンド」</h2>
<p><strong>正しくは: ディーラーの見せ札が7以上ならヒット。</strong> ディーラーが7以上を見せているときは、17以上を作られることが多く、16以下でスタンドしてもほとんど勝てません。バーストの危険があってもヒットした方が、長い目で見て損が少なくなります。<a href="./hard-hands.html">ハードハンドの基本戦略</a></p>

<h2>3. 「ディーラーと同じように17までヒットすればいい」</h2>
<p><strong>正しくは: 不利になる。</strong> ディーラーと同じルールで打っても互角にはなりません。プレイヤーが先にバーストすると、ディーラーがその後バーストしても負けになるためです。この打ち方のハウスエッジは5%前後といわれ、基本戦略（約0.5%前後）よりはるかに不利です。</p>

<h2>4. 「10・10は分けて2回勝つチャンス」</h2>
<p><strong>正しくは: 10・10はスプリットしない。</strong> 20はとても強い手です。分けると、その強い20を捨てて弱い可能性のある手を2つ作ることになります。ディーラーが弱く見えても、スタンドが正解です。<a href="./pairs.html">ペアの基本戦略</a></p>

<h2>5. 「流れやツキがある」「負けが続いたら次は勝てる」</h2>
<p><strong>正しくは: 前の勝ち負けは次の結果に影響しない。</strong> 勝ち負けの続き方には意味がありません。影響するのは、残りの山札の中身（カウンティングで分かるもの）だけです。</p>

<h2>6. 「下手なプレイヤーがいるとテーブル全体が負ける」</h2>
<p><strong>正しくは: 長い目で見ると影響しない。</strong> ほかの人がヒットしたかどうかで、次に来るカードが自分に有利になるか不利になるかは、前もって分かりません。気になる場面だけ覚えているため、そう感じやすいだけです。</p>

<h2>7. 「6対5の配当でも大した違いはない」</h2>
<p><strong>正しくは: 大きな違いがある。</strong> ブラックジャックの配当が3対2から6対5になると、ハウスエッジはおよそ1.4%上がります。基本戦略で減らせる分の何倍にもなるので、6対5のテーブルは避けるのが賢明です。</p>

<h2>8. 「賭け方を工夫すれば勝てる」</h2>
<p><strong>正しくは: 賭け方で期待値は変わらない。</strong> 負けたら賭け金を倍にする方法（マーチンゲール法）などは、勝つ回数が増えたように見えても、まれに起きる大きな負けで取り返されます。どんな賭け方でも、1回ごとの不利さは変わりません。ほかの決め方とあわせて、<a href="./betting-systems.html">賭ける額の決め方を比べる</a>で計算して確かめています。</p>

<h2>9. 「基本戦略を使えば勝てる」</h2>
<p><strong>正しくは: 損を最小にする方法。</strong> 基本戦略は、ハウスエッジをできるだけ小さくするための方法です。それでもわずかにカジノ側が有利なので、長い目で見れば勝ち続けることはできません。学習や頭の体操として楽しむのがおすすめです。</p>

<div class="note">当サイトは学習・娯楽目的の情報サイトです。実際の金銭を賭けるギャンブルを推奨するものではありません。</div>
""")

# ====================================================================== English
E["ja"]["betting-systems.html"] = ("賭ける額の決め方を比べる", "マーチンゲール法・パーレー法・ダランベール法・ココモ法・1-3-2-6法・フラットベット。賭ける額の決め方ごとのやり方と特徴を、基本戦略どおりに打った5万人分のシミュレーションで比べます。", """
<p class="lead">「負けたら倍にする」のように、前の結果で次に賭ける額を変えるやり方（ベッティングシステム）がいくつも知られています。ここではそれぞれのやり方と特徴を紹介し、同じ条件で賭け続けたらどうなるかを計算して比べます。結論から言うと、<strong>賭ける額の決め方ではハウスエッジは変わらず、変わるのは結果のばらつきだけ</strong>です。ハウスエッジを変えるのは、打ち方（基本戦略）のほうです。</p>

<h2>比べた条件</h2>
<p>持ち点100単位から始め、1回目は5単位を賭けます。打ち方はすべて基本戦略どおりで、ルールはトレーナーの初期設定と同じです（6デッキ・S17・スプリット後のダブルダウンあり・サレンダーなし・ブラックジャックの配当は3対2・インシュランスはしない）。5万人がそれぞれ200回賭けたとして計算しました。</p>
<p>勝ち負けは、その回で持ち点が増えたか減ったかで決めます（ダブルダウンやブラックジャックで勝っても、勝ちは1回です）。引き分けは、次も同じ額を賭けます。持ち点が足りないときは残りを全部賭け、0になったらそこで終わりです。ダブルダウンやスプリットで足す分が足りないときは、それをせずに打ちます（ダブルダウンの代わりにヒットなど）。</p>
<p>グラフの線は、そのうち20人の持ち点の動きです（結果の良い人から悪い人まで、偏らないように選んでいます）。点線が始めの100で、グラフはすべて同じ目盛りです。</p>

<h2>フラットベット（毎回同じ額）</h2>
<p><strong>やり方：</strong>勝っても負けても、毎回同じ額（5単位）を賭けます。</p>
<p><strong>特徴：</strong>いちばん単純で、持ち点の動きがゆるやかです。賭けた合計も0になった人も、6つの中でいちばん少なくなりました。ただし、ばらつきが小さいだけで、勝てる方法ではありません。</p>
{{sim.chart.flat}}

<h2>マーチンゲール法（負けたら倍）</h2>
<p><strong>やり方：</strong>負けたら次は倍の額（5→10→20→40…）、勝ったら最初の5に戻します。</p>
<p><strong>特徴：</strong>一度勝てばそれまでの負けを取り戻せるので、少しずつ増える人が多く見えます。けれども負けが続くと額が急に大きくなり、5回続けて負けると次は80単位で、持ち点100では続けられません。グラフでは、右上へ伸びていた線が一度に0まで落ちています。ブラックジャックでは、ダブルダウンやスプリットで負けると、賭けた額の倍を失うこともあります。</p>
{{sim.chart.martingale}}

<h2>パーレー法（勝ったら倍）</h2>
<p><strong>やり方：</strong>勝ったら次は倍の額にします（5→10→20）。3連勝するか、負けたら5に戻します。</p>
<p><strong>特徴：</strong>マーチンゲール法の逆で、負けたときに失うのはふつう最初の5だけです。そのかわり、連勝して大きく増える回は少ししかありません。</p>
{{sim.chart.parlay}}

<h2>ダランベール法（1つずつ増減）</h2>
<p><strong>やり方：</strong>負けたら賭ける額を5増やし、勝ったら5減らします（最初の5より下げません）。</p>
<p><strong>特徴：</strong>マーチンゲール法より額の増え方がゆるやかで、安全そうに見えます。けれども負けが勝ちより多い時間が続くと額が少しずつ大きくなり、賭けた合計は6つの中でいちばん多くなりました。</p>
{{sim.chart.dalembert}}

<h2>ココモ法（前の2回の合計）</h2>
<p><strong>やり方：</strong>負けたら、前の2回の額を足した額を賭けます（5→5→10→15→25→40…）。勝ったら5に戻します。</p>
<p><strong>特徴：</strong>マーチンゲール法よりゆるやかに額が増えます。もとは払い戻しが3倍の賭けで使われるやり方で、ブラックジャックのふつうの勝ち（賭けた額と同じだけ増える）では、勝っても負けを全部は取り戻せないことがあります。</p>
{{sim.chart.cocomo}}

<h2>1-3-2-6法（勝つたびに決まった順）</h2>
<p><strong>やり方：</strong>最初の額を1として、勝つたびに 1→3→2→6 の順に額を変えます（5→15→10→30）。負けるか、4回続けて勝ったら1に戻します。</p>
<p><strong>特徴：</strong>連勝したときだけ大きく増え、負けたときの損はパーレー法と同じように小さく抑えるやり方です。連勝はそう続かないので、ほとんどの回は最初の数回で1に戻ります。</p>
{{sim.chart.1326}}

<h2>まとめて比べる</h2>
{{sim.table}}
<p class="sim-note">収支・賭けた合計は1人あたりの平均（単位）。増えた・0になったは人の割合。賭けた合計は最初に賭けた額の合計（ダブルダウン・スプリットで足した分は入れない）。減り＝減った量 ÷ 賭けた合計。</p>
<p>どのやり方でも、平均すると持ち点は減っています。そして、<strong>賭けた合計に対する減り</strong>は、どれもおよそ{{sim.lossmin}}〜{{sim.lossmax}}%で、基本戦略どおりに打ったときのハウスエッジ（約{{sim.edge.basic}}%）の近くに集まっています。ブラックジャックは、ダブルダウンやスプリットがあって1回ごとの結果の幅が大きいので、計算のばらつきで少し上下します。また、残りを全部賭ける場面が多いやり方は、ダブルダウンやスプリットができない場面が増えるぶん、少し減りやすくなります。</p>
<p>違うのは<strong>ばらつき</strong>です。マーチンゲール法やダランベール法は「少し増えた」時間が長いぶん、最後に大きく減る人が多くなります。フラットベットは0になる人が少ないですが、それは減り方がゆるやかなだけです。</p>

<h2>打ち方を変えると、減り方が変わる</h2>
<p>賭ける額の決め方ではハウスエッジは変わりませんが、打ち方では変わります。同じフラットベットのまま、打ち方だけを「ディーラーと同じ打ち方」（17以上でスタンド、ダブルダウン・スプリットはしない）に変えて計算しました。</p>
{{sim.chart.flat_dealer}}
{{sim.table2}}
<p>減りは約{{sim.loss.flat}}%から約{{sim.loss.flat_dealer}}%へ、およそ10倍になりました。ディーラーと同じ打ち方では、自分が先にバーストすると、そのあとディーラーがバーストしても負けになるためです（<a href="./myths.html">よくある間違いと迷信</a>）。基本戦略どおりに打つかどうかは、賭ける額をどう決めるかより、ずっと大きな違いになります。</p>

<h2>カードカウンティングは別の話</h2>
<p>ここで比べたのは、前の勝ち負けで次の額を変えるやり方です。前の勝ち負けは次の勝負の確率を変えないので、ハウスエッジも変わりません。</p>
<p>一方、カードカウンティングは、すでに配られたカードから残りの山札の中身を読み、プレイヤーに有利なときに額を増やすやり方です。残りのカードが変わると次の勝負の確率も変わるので、理屈の上では有利にできます。ただし、正確に数え続けるのは難しく、多くのカジノでは歓迎されません（<a href="./card-counting.html">カードカウンティング入門</a>）。</p>

<h2>おすすめのやり方はある？</h2>
<p>勝つためのおすすめのやり方はありません。どのやり方も、長く続けるほどハウスエッジのぶん減っていきます。</p>
<p>それでも減り方を小さくしたいなら、考え方は次のとおりです。</p>
<ul>
<li><strong>基本戦略どおりに打つ</strong>：減り方を小さくする、いちばん大きな方法です（ハウスエッジ約{{sim.edge.basic}}%。ディーラーと同じ打ち方では約{{sim.edge.dealer}}%）。</li>
<li><strong>ルールのよいテーブルを選ぶ</strong>：ブラックジャックの配当が6対5のテーブルは、3対2よりハウスエッジがおよそ1.4%上がります。</li>
<li><strong>同じ小さい額で賭ける</strong>：減る量は「賭けた合計 × ハウスエッジ」なので、賭けた合計が少ないほど減る量も小さくなります。負けを取り戻そうと額を上げるやり方は、賭けた合計を大きくします。</li>
<li><strong>やめるところを先に決める</strong>：何回で、または持ち点がいくつになったらやめるかを、始める前に決めておきます。</li>
</ul>

<div class="note"><a href="./">トレーナー</a>の判断練習と実戦練習で、基本戦略どおりに打てるかを確かめられます。</div>
""")

HUB_MORE["en"] = dict(heading="Learn more", items={
    "card-counting.html": "How the Hi-Lo count works, the true count, and how to practice",
    "glossary.html": "What hit, soft hand, peek, shoe and other common terms mean",
    "myths.html": "Common misconceptions, from insurance to \"always stand on 16\"",
    "betting-systems.html": 'Martingale and other betting systems, compared with a simulation'})

E["en"]["card-counting.html"] = ("Card Counting for Beginners (Hi-Lo)", "The basics of blackjack card counting: how the Hi-Lo count works, the running count and true count, how to practice, and what to know about casinos.", """
<p class="lead">Card counting means keeping track of the cards already dealt to judge whether the rest of the shoe favors the player or the dealer. This page covers the basics of Hi-Lo, the most widely used counting system.</p>

<h2>Why the shoe gets better or worse</h2>
<p>In blackjack, dealt cards do not go back into the shoe until it is reshuffled, so the cards that remain shift as the game goes on.</p>
<p>The more <strong>10s, face cards and Aces</strong> left in the shoe, the better for the player: blackjacks (paid 3 to 2) come more often, double downs succeed more often, and the dealer busts more often when drawing to 16 or less. When many <strong>2–6</strong> cards remain, the dealer makes 17 or more more easily, which is bad for the player.</p>

<h2>How to count with Hi-Lo</h2>
<p>Add the following value for each card you see.</p>
<div class="table-wrap"><table>
<tr><th>Card</th><th>Value</th></tr>
<tr><td>2, 3, 4, 5, 6</td><td>+1</td></tr>
<tr><td>7, 8, 9</td><td>0</td></tr>
<tr><td>10, J, Q, K, A</td><td>−1</td></tr>
</table></div>
<p>Counting a full 52-card deck always ends at exactly 0. The total for every card since the shuffle is called the <strong>running count</strong>.</p>
<p>Example: if 5, K, 3, 9, A, 6 come out, that is +1 −1 +1 0 −1 +1, so the running count is <strong>+1</strong>.</p>

<h2>The true count</h2>
<p>A running count of +6 means more with one deck left than with five. So you divide the running count by the number of decks left to get the <strong>true count</strong>.</p>
<p>Example: a running count of +6 with 3 decks left is a true count of +6 ÷ 3 = <strong>+2</strong>. The higher the true count, the better the rest of the shoe is for the player.</p>

<h2>What the count is used for</h2>
<ul>
<li><strong>Bet sizing</strong>: the basic idea is to bet more when the true count is high and the minimum when it is low.</li>
<li><strong>Strategy deviations (indexes)</strong>: at some counts, a play different from basic strategy becomes correct. For example, take insurance when the true count is +3 or higher. Master basic strategy first.</li>
</ul>

<h2>How to practice</h2>
<ol>
<li><strong>Count down a deck</strong>: turn over a deck card by card and check that you end at 0. Once you are comfortable, turn two cards at a time to build speed.</li>
<li><strong>Learn the canceling pairs</strong>: pairs like 5 and K or 3 and A add up to 0. Seeing pairs makes counting faster.</li>
<li><strong>Count in a real game flow</strong>: in the trainer's "Full-hand drill", turn on "Card counting practice" in Settings to answer the running count at the end of each hand and see the decks left and the true count.</li>
</ol>

<h2>What to know about casinos</h2>
<ul>
<li>Card counting is not illegal, but many casinos do not welcome it. If they notice, they may refuse to let you play or ask you to leave.</li>
<li>Counting does not help with continuous shuffling machines.</li>
<li>The edge from counting is small and short-term swings are very large. It is not a sure way to win.</li>
</ul>

<div class="note">This site presents card counting as learning and mental exercise only. It does not encourage gambling with real money.</div>
""")

E["en"]["glossary.html"] = ("Blackjack Glossary", "A glossary of common blackjack terms, from hit, stand and double down to soft hands, peek, shoe, penetration and true count.", """
<p class="lead">Common terms you will see in blackjack and basic strategy guides, grouped by topic.</p>

<h2>Player actions</h2>
<dl class="glossary">
<dt>Hit</dt><dd>Take another card.</dd>
<dt>Stand</dt><dd>Take no more cards and play the total you have.</dd>
<dt>Double down</dt><dd>Double your bet and take exactly one more card.</dd>
<dt>Split</dt><dd>When your first two cards have the same rank, split them into two hands, with an equal bet on the new hand.</dd>
<dt>Surrender</dt><dd>Give up the hand after seeing your first two cards and get half your bet back.</dd>
<dt>Insurance</dt><dd>A side bet against a dealer blackjack, offered when the dealer shows an Ace. Basic strategy says never take it.</dd>
<dt>Even money</dt><dd>Taking a 1-to-1 payout right away when you have blackjack and the dealer shows an Ace. It works out the same as insurance, so basic strategy declines it.</dd>
</dl>

<h2>Hands and results</h2>
<dl class="glossary">
<dt>Blackjack (natural)</dt><dd>An Ace and a 10-value card (10, J, Q, K) as your first two cards. Usually pays 3 to 2.</dd>
<dt>Bust</dt><dd>Going over 21. The hand loses immediately.</dd>
<dt>Push</dt><dd>A tie with the dealer.</dd>
<dt>Hard hand</dt><dd>A hand without an Ace, or where the Ace can only count as 1. <a href="./hard-hands.html">Basic strategy for hard hands</a></dd>
<dt>Soft hand</dt><dd>A hand where an Ace can count as 11 without busting (for example, A+6 = soft 17). <a href="./soft-hands.html">Basic strategy for soft hands</a></dd>
<dt>Pair</dt><dd>Two cards of the same rank, where you decide whether to split. <a href="./pairs.html">Basic strategy for pairs</a></dd>
<dt>Upcard</dt><dd>The dealer's face-up card. Basic strategy decisions are based on it.</dd>
<dt>Hole card</dt><dd>The dealer's face-down card.</dd>
</dl>

<h2>Rules</h2>
<dl class="glossary">
<dt>S17 / H17</dt><dd>S17: the dealer stands on soft 17. H17: the dealer hits soft 17. <a href="./house-rules.html">How house rules change basic strategy</a></dd>
<dt>DAS (double after split)</dt><dd>A rule that lets you double down on a hand after splitting.</dd>
<dt>Late surrender (LS)</dt><dd>Surrender that is only allowed after the dealer checks for blackjack.</dd>
<dt>Peek</dt><dd>When the dealer shows an Ace or 10-value card, checking the hole card for blackjack before players act.</dd>
<dt>3 to 2 / 6 to 5</dt><dd>The payout for a blackjack. 6-to-5 tables are much worse for the player.</dd>
<dt>Deck</dt><dd>One set of 52 cards. Casinos often shuffle 4–8 decks together.</dd>
<dt>Shoe</dt><dd>The box that holds several decks for dealing. Also used to mean the cards themselves.</dd>
<dt>Penetration (cut)</dt><dd>How much of the shoe is dealt before reshuffling. The cut card is often placed about three quarters of the way in.</dd>
</dl>

<h2>Strategy</h2>
<dl class="glossary">
<dt>Basic strategy</dt><dd>The mathematically best action for every combination of your hand and the dealer's upcard. <a href="./guide.html">What is basic strategy?</a></dd>
<dt>House edge</dt><dd>The casino's long-term advantage. With basic strategy it is said to be around 0.5% (depending on the rules).</dd>
<dt>Hi-Lo</dt><dd>The most common counting system: 2–6 count +1, 7–9 count 0, 10s, face cards and Aces count −1. <a href="./card-counting.html">Card counting for beginners</a></dd>
<dt>Running count</dt><dd>The total of the card values since the shuffle.</dd>
<dt>True count</dt><dd>The running count divided by the decks left. The higher, the better for the player.</dd>
<dt>Index</dt><dd>The count at which you switch from the basic strategy play to a different play.</dd>
</dl>
""")

E["en"]["myths.html"] = ("Common Blackjack Mistakes and Myths", "Common blackjack mistakes and myths explained with basic strategy: is insurance worth it, should you always stand on 12–16, can you just play like the dealer, and can betting systems win?", """
<p class="lead">Blackjack is full of ideas that sound reasonable but actually cost you money. Here are the most common ones, explained with the logic of basic strategy.</p>

<h2>1. "Insurance protects you"</h2>
<p><strong>In fact: never take insurance.</strong> Insurance pays 2 to 1 if the dealer's hole card is a 10-value card. To break even, that card would need to be a 10-value card at least one third of the time, but in a multi-deck game it is only about 30%. It loses money in the long run, so basic strategy always declines it. Even money when you have blackjack is the same bet. In the <a href="../?lang=en">trainer</a>, turn on Insurance in Settings to practice turning it down during the Full-hand drill.</p>

<h2>2. "Stand on 12–16 because you might bust"</h2>
<p><strong>In fact: hit against a dealer 7 or higher.</strong> When the dealer shows 7 or higher, they often make 17 or more, so standing on 16 or less rarely wins. Hitting loses less in the long run, even with the bust risk. <a href="./hard-hands.html">Basic strategy for hard hands</a></p>

<h2>3. "Just play like the dealer and hit to 17"</h2>
<p><strong>In fact: it puts you at a disadvantage.</strong> Copying the dealer's rules does not make the game even, because if you bust first you lose even if the dealer busts later. This approach is said to give the house an edge of around 5%, far worse than basic strategy (around 0.5%).</p>

<h2>4. "10-10 is a chance to win twice"</h2>
<p><strong>In fact: never split 10-10.</strong> 20 is a very strong hand. Splitting throws it away for two hands that may be weaker. Stand, even when the dealer looks weak. <a href="./pairs.html">Basic strategy for pairs</a></p>

<h2>5. "There are streaks; after a losing run a win is due"</h2>
<p><strong>In fact: past results do not change the next hand.</strong> Winning and losing streaks have no meaning. The only thing that matters is what is left in the shoe, which is what card counting tracks.</p>

<h2>6. "A bad player at the table makes everyone lose"</h2>
<p><strong>In fact: it makes no difference in the long run.</strong> Whether another player hits or not, you cannot know in advance whether the next card helps or hurts you. It only feels that way because we remember the painful moments.</p>

<h2>7. "6-to-5 blackjack is about the same"</h2>
<p><strong>In fact: it is much worse.</strong> When a blackjack pays 6 to 5 instead of 3 to 2, the house edge rises by about 1.4%, several times what basic strategy saves you. It is wise to avoid 6-to-5 tables.</p>

<h2>8. "The right betting system can beat the game"</h2>
<p><strong>In fact: betting systems do not change the expected value.</strong> Systems like doubling after every loss (the Martingale) seem to win often, but the rare big loss wipes out the gains. No betting pattern changes the disadvantage of each hand. See <a href="./betting-systems.html">Comparing Betting Systems</a> for a simulation of this and other systems.</p>

<h2>9. "Basic strategy wins"</h2>
<p><strong>In fact: it minimizes losses.</strong> Basic strategy makes the house edge as small as possible, but the casino still keeps a small advantage, so you cannot keep winning over the long run. Enjoy it as learning and mental exercise.</p>

<div class="note">This site is for learning and entertainment only. It does not encourage gambling with real money.</div>
""")

# ====================================================================== Español
E["en"]["betting-systems.html"] = ('Comparing Betting Systems', "Martingale, Paroli, D'Alembert, Cocomo, 1-3-2-6 and flat betting: how each way of sizing your bets works, compared with a simulation of 50,000 players using basic strategy.", """
<p class="lead">There are many well-known ways to change your next bet based on the last result, such as "double after a loss" (betting systems). This page explains how each one works and what it is like, then compares them by simulating many players under the same conditions. In short, <strong>the way you size your bets does not change the house edge; the only thing that changes is how spread out the results are</strong>. What changes the house edge is how you play your hands (basic strategy).</p>

<h2>Conditions</h2>
<p>Each player starts with 100 units and first bets 5 units. Every hand is played with basic strategy, under the trainer's default rules (6 decks, S17, double after split allowed, no surrender, blackjack pays 3 to 2, no insurance). We simulated 50,000 players betting 200 times each.</p>
<p>A hand counts as a win or a loss by whether the points went up or down (a win with a double down or a blackjack is still one win). After a push, the same amount is bet again. When a player has less than the next bet, they bet everything they have left, and they stop at 0. When there are not enough points to double down or split, the hand is played without doing so (for example, hit instead of doubling).</p>
<p>The lines in each chart show 20 of those players (picked evenly from the best results to the worst, so the sample is not lopsided). The dotted line is the starting 100, and all the charts use the same scale.</p>

<h2>Flat betting (the same amount every time)</h2>
<p><strong>How it works:</strong> bet the same amount (5 units) every time, win or lose.</p>
<p><strong>What it is like:</strong> the simplest system, and the points move slowly. It had both the smallest total bet and the fewest players hitting 0 of the six. But it only has a smaller spread; it is not a way to win.</p>
{{sim.chart.flat}}

<h2>Martingale (double after a loss)</h2>
<p><strong>How it works:</strong> after a loss, double the next bet (5→10→20→40…); after a win, go back to 5.</p>
<p><strong>What it is like:</strong> one win recovers the earlier losses, so many players seem to gain a little at a time. But during a losing run the bet grows fast: after 5 losses in a row the next bet is 80 units, which a 100-unit bankroll cannot cover. In the chart, lines that were climbing drop to 0 all at once. In blackjack, losing a double down or a split can also cost twice your bet.</p>
{{sim.chart.martingale}}

<h2>Paroli (double after a win)</h2>
<p><strong>How it works:</strong> after a win, double the next bet (5→10→20). Go back to 5 after 3 wins in a row or after a loss.</p>
<p><strong>What it is like:</strong> the opposite of the Martingale: a loss usually costs only the first 5. In exchange, the big gains from a winning streak come only rarely.</p>
{{sim.chart.parlay}}

<h2>D'Alembert (up or down by one step)</h2>
<p><strong>How it works:</strong> after a loss, raise the bet by 5; after a win, lower it by 5 (never below the first 5).</p>
<p><strong>What it is like:</strong> the bet grows more gently than in the Martingale, so it looks safer. But when losses outnumber wins for a while, the bet slowly gets bigger, and the total amount bet was the largest of the six.</p>
{{sim.chart.dalembert}}

<h2>Cocomo (sum of the last two bets)</h2>
<p><strong>How it works:</strong> after a loss, bet the sum of the last two bets (5→5→10→15→25→40…); after a win, go back to 5.</p>
<p><strong>What it is like:</strong> the bet grows more gently than in the Martingale. It was originally meant for bets that pay 3 to 1; with an ordinary blackjack win (even money), a win does not always recover all the losses.</p>
{{sim.chart.cocomo}}

<h2>1-3-2-6 (a fixed order after each win)</h2>
<p><strong>How it works:</strong> taking the first bet as 1, change the bet in the order 1→3→2→6 after each win (5→15→10→30). Go back to 1 after a loss or after 4 wins in a row.</p>
<p><strong>What it is like:</strong> it gains a lot only on a winning streak, while keeping losses small, as in the Paroli. Streaks rarely last, so most rounds go back to 1 within the first few bets.</p>
{{sim.chart.1326}}

<h2>Side-by-side comparison</h2>
{{sim.table}}
<p class="sim-note">Net and total bet are averages per player (in units). Gained and Hit 0 are shares of players. Total bet is the sum of the first bets (extra bets for doubles and splits are not included). Loss rate = amount lost ÷ total bet.</p>
<p>With every system, the points go down on average. And the <strong>loss rate (amount lost ÷ total bet)</strong> is about {{sim.lossmin}}–{{sim.lossmax}}% for all of them, close to the house edge with basic strategy (about {{sim.edge.basic}}%). Blackjack results vary a lot from hand to hand because of doubles and splits, so the numbers move a little with the randomness of the simulation. Systems that often bet everything left also lose slightly faster, because there are more hands where they cannot double down or split.</p>
<p>What differs is the <strong>spread</strong>. With the Martingale and the D'Alembert, players spend a long time "a little ahead", and more of them lose big at the end. Fewer flat bettors hit 0, but only because they lose more slowly.</p>

<h2>How you play changes how fast you lose</h2>
<p>The way you size your bets does not change the house edge, but the way you play does. We kept flat betting and changed only the playing style to "play like the dealer" (stand on 17 or more, never double down or split).</p>
{{sim.chart.flat_dealer}}
{{sim.table2}}
<p>The loss rate went from about {{sim.loss.flat}}% to about {{sim.loss.flat_dealer}}%, roughly ten times higher. When you play like the dealer, if you bust first you lose even if the dealer busts later (<a href="./myths.html">Common Blackjack Mistakes and Myths</a>). Whether you follow basic strategy makes a much bigger difference than how you size your bets.</p>

<h2>Card counting is a different matter</h2>
<p>The systems compared here change the next bet based on past wins and losses. Past results do not change the odds of the next hand, so they do not change the house edge either.</p>
<p>Card counting, on the other hand, uses the cards already dealt to judge what is left in the shoe, and raises the bet when the remaining cards favor the player. When the remaining cards change, the odds of the next hand change too, so in theory it can give the player an edge. But counting accurately is hard, and most casinos do not welcome it (<a href="./card-counting.html">Card Counting for Beginners</a>).</p>

<h2>Is there a system to recommend?</h2>
<p>There is no system that helps you win. With every system, the longer you play, the more you lose, by the house edge.</p>
<p>If you still want to lose more slowly, these are the ideas that matter:</p>
<ul>
<li><strong>Play basic strategy</strong>: the single biggest way to lose more slowly (house edge about {{sim.edge.basic}}%; about {{sim.edge.dealer}}% if you play like the dealer).</li>
<li><strong>Choose tables with good rules</strong>: at a table where blackjack pays 6 to 5, the house edge is about 1.4% higher than at 3 to 2.</li>
<li><strong>Bet the same small amount</strong>: the amount lost is "total bet × house edge", so the smaller your total bet, the less you lose. Systems that raise the bet to win back losses make the total bet bigger.</li>
<li><strong>Decide when to stop before you start</strong>: decide in advance after how many hands, or at how many points, you will stop.</li>
</ul>

<div class="note">In the <a href="../?lang=en">trainer</a>, the Decision drill and the Full-hand drill let you check whether you can play by basic strategy.</div>
""")

HUB_MORE["es"] = dict(heading="Aprende más", items={
    "card-counting.html": "Cómo funciona el conteo Hi-Lo, el conteo real y cómo practicar",
    "glossary.html": "Qué significan pedir, mano blanda, peek, sabot y otros términos",
    "myths.html": "Errores frecuentes, desde el seguro hasta «plantarse siempre con 16»",
    "betting-systems.html": 'La martingala y otros sistemas de apuesta, comparados con una simulación'})

E["es"]["card-counting.html"] = ("Introducción al conteo de cartas (Hi-Lo)", "Lo básico del conteo de cartas en blackjack: cómo funciona el sistema Hi-Lo, el conteo corrido y el conteo real, cómo practicar y qué saber sobre los casinos.", """
<p class="lead">Contar cartas consiste en llevar la cuenta de las cartas ya repartidas para saber si el resto del sabot favorece al jugador o al crupier. Esta página explica lo básico de Hi-Lo, el sistema de conteo más usado.</p>

<h2>Por qué el sabot mejora o empeora</h2>
<p>En el blackjack, las cartas repartidas no vuelven al sabot hasta que se baraja de nuevo, así que las cartas que quedan cambian a medida que avanza el juego.</p>
<p>Cuantos más <strong>10, figuras y Ases</strong> queden, mejor para el jugador: salen más blackjacks (pagados 3 a 2), los dobles salen bien más a menudo y el crupier se pasa más cuando pide con 16 o menos. Si quedan muchas cartas de <strong>2 a 6</strong>, el crupier llega a 17 o más con más facilidad, lo que perjudica al jugador.</p>

<h2>Cómo contar con Hi-Lo</h2>
<p>Suma el siguiente valor por cada carta que veas.</p>
<div class="table-wrap"><table>
<tr><th>Carta</th><th>Valor</th></tr>
<tr><td>2, 3, 4, 5, 6</td><td>+1</td></tr>
<tr><td>7, 8, 9</td><td>0</td></tr>
<tr><td>10, J, Q, K, A</td><td>−1</td></tr>
</table></div>
<p>Al contar una baraja completa de 52 cartas siempre se termina en 0 exacto. El total de todas las cartas desde que se barajó se llama <strong>conteo corrido</strong>.</p>
<p>Ejemplo: si salen 5, K, 3, 9, A, 6, son +1 −1 +1 0 −1 +1, así que el conteo corrido es <strong>+1</strong>.</p>

<h2>El conteo real</h2>
<p>Un conteo corrido de +6 significa más con una baraja restante que con cinco. Por eso se divide el conteo corrido entre las barajas que quedan para obtener el <strong>conteo real</strong>.</p>
<p>Ejemplo: un conteo corrido de +6 con 3 barajas restantes da un conteo real de +6 ÷ 3 = <strong>+2</strong>. Cuanto más alto el conteo real, mejor es el resto del sabot para el jugador.</p>

<h2>Para qué sirve el conteo</h2>
<ul>
<li><strong>Ajustar la apuesta</strong>: la idea básica es apostar más cuando el conteo real es alto y el mínimo cuando es bajo.</li>
<li><strong>Desviaciones de la estrategia (índices)</strong>: con ciertos conteos, una jugada distinta de la estrategia básica pasa a ser la correcta. Por ejemplo, tomar el seguro cuando el conteo real es +3 o más. Domina primero la estrategia básica.</li>
</ul>

<h2>Cómo practicar</h2>
<ol>
<li><strong>Cuenta una baraja</strong>: ve dando la vuelta a una baraja carta por carta y comprueba que terminas en 0. Cuando te sientas cómodo, gira dos cartas a la vez para ganar velocidad.</li>
<li><strong>Aprende las parejas que se anulan</strong>: parejas como 5 y K o 3 y A suman 0. Verlas en pareja hace el conteo más rápido.</li>
<li><strong>Cuenta en una partida real</strong>: en la «Práctica de partida» del entrenador, activa «Práctica de conteo de cartas» en Ajustes para responder el conteo corrido al final de cada mano y ver las barajas restantes y el conteo real.</li>
</ol>

<h2>Qué saber sobre los casinos</h2>
<ul>
<li>Contar cartas no es ilegal, pero muchos casinos no lo aceptan. Si lo notan, pueden negarte el juego o pedirte que te vayas.</li>
<li>El conteo no sirve con barajadoras continuas.</li>
<li>La ventaja que da el conteo es pequeña y las rachas a corto plazo son muy grandes. No es una forma segura de ganar.</li>
</ul>

<div class="note">Este sitio presenta el conteo de cartas solo como aprendizaje y ejercicio mental. No fomenta las apuestas con dinero real.</div>
""")

E["es"]["glossary.html"] = ("Glosario de blackjack", "Glosario de los términos más comunes del blackjack: pedir, plantarse y doblar, manos blandas, peek, sabot, penetración y conteo real.", """
<p class="lead">Términos comunes que verás en el blackjack y en las guías de estrategia básica, agrupados por tema.</p>

<h2>Acciones del jugador</h2>
<dl class="glossary">
<dt>Pedir (hit)</dt><dd>Tomar otra carta.</dd>
<dt>Plantarse (stand)</dt><dd>No tomar más cartas y jugar con el total que tienes.</dd>
<dt>Doblar (double down)</dt><dd>Duplicar la apuesta y recibir exactamente una carta más.</dd>
<dt>Separar (split)</dt><dd>Cuando tus dos primeras cartas tienen el mismo valor, dividirlas en dos manos, con una apuesta igual en la nueva mano.</dd>
<dt>Rendirse (surrender)</dt><dd>Abandonar la mano tras ver tus dos primeras cartas y recuperar la mitad de la apuesta.</dd>
<dt>Seguro (insurance)</dt><dd>Apuesta adicional contra un blackjack del crupier, ofrecida cuando muestra un As. La estrategia básica dice no tomarlo nunca.</dd>
<dt>Pago par (even money)</dt><dd>Cobrar 1 a 1 en el acto cuando tienes blackjack y el crupier muestra un As. Equivale al seguro, así que la estrategia básica lo rechaza.</dd>
</dl>

<h2>Manos y resultados</h2>
<dl class="glossary">
<dt>Blackjack (natural)</dt><dd>Un As y una carta de valor 10 (10, J, Q, K) como dos primeras cartas. Suele pagar 3 a 2.</dd>
<dt>Pasarse (bust)</dt><dd>Superar 21. La mano pierde de inmediato.</dd>
<dt>Empate (push)</dt><dd>Mismo total que el crupier.</dd>
<dt>Mano dura</dt><dd>Mano sin As, o en la que el As solo puede valer 1. <a href="./hard-hands.html">Estrategia básica para manos duras</a></dd>
<dt>Mano blanda</dt><dd>Mano en la que un As puede valer 11 sin pasarse (por ejemplo, A+6 = 17 blando). <a href="./soft-hands.html">Estrategia básica para manos blandas</a></dd>
<dt>Pareja</dt><dd>Dos cartas del mismo valor, con las que decides si separar. <a href="./pairs.html">Estrategia básica para parejas</a></dd>
<dt>Carta visible</dt><dd>La carta boca arriba del crupier. Las decisiones de la estrategia básica se basan en ella.</dd>
<dt>Carta oculta</dt><dd>La carta boca abajo del crupier.</dd>
</dl>

<h2>Reglas</h2>
<dl class="glossary">
<dt>S17 / H17</dt><dd>S17: el crupier se planta con 17 blando. H17: el crupier pide con 17 blando. <a href="./house-rules.html">Cómo cambian las reglas de la casa la estrategia básica</a></dd>
<dt>DAS (doblar tras separar)</dt><dd>Regla que permite doblar en una mano después de separar.</dd>
<dt>Rendición tardía (LS)</dt><dd>Rendición que solo se permite después de que el crupier compruebe si tiene blackjack.</dd>
<dt>Peek</dt><dd>Cuando el crupier muestra un As o una carta de valor 10, mira su carta oculta para comprobar si tiene blackjack antes de que jueguen los jugadores.</dd>
<dt>3 a 2 / 6 a 5</dt><dd>El pago de un blackjack. Las mesas 6 a 5 son mucho peores para el jugador.</dd>
<dt>Baraja</dt><dd>Un juego de 52 cartas. Los casinos suelen mezclar de 4 a 8 barajas.</dd>
<dt>Sabot (shoe)</dt><dd>La caja que contiene varias barajas para repartir. También se usa para referirse a las propias cartas.</dd>
<dt>Penetración (corte)</dt><dd>Qué parte del sabot se reparte antes de volver a barajar. La carta de corte suele ponerse hacia las tres cuartas partes.</dd>
</dl>

<h2>Estrategia</h2>
<dl class="glossary">
<dt>Estrategia básica</dt><dd>La mejor jugada matemática para cada combinación de tu mano y la carta visible del crupier. <a href="./guide.html">¿Qué es la estrategia básica?</a></dd>
<dt>Ventaja de la casa</dt><dd>La ventaja del casino a largo plazo. Con la estrategia básica se dice que ronda el 0,5 % (según las reglas).</dd>
<dt>Hi-Lo</dt><dd>El sistema de conteo más común: 2–6 cuentan +1, 7–9 cuentan 0, 10, figuras y Ases cuentan −1. <a href="./card-counting.html">Introducción al conteo de cartas</a></dd>
<dt>Conteo corrido</dt><dd>La suma de los valores de las cartas desde que se barajó.</dd>
<dt>Conteo real</dt><dd>El conteo corrido dividido entre las barajas restantes. Cuanto más alto, mejor para el jugador.</dd>
<dt>Índice</dt><dd>El conteo a partir del cual cambias la jugada de la estrategia básica por otra.</dd>
</dl>
""")

E["es"]["myths.html"] = ("Errores y mitos comunes del blackjack", "Errores y mitos comunes del blackjack explicados con la estrategia básica: ¿conviene el seguro?, ¿hay que plantarse siempre con 12–16?, ¿basta con jugar como el crupier?, ¿funcionan los sistemas de apuestas?", """
<p class="lead">El blackjack está lleno de ideas que suenan razonables pero que en realidad hacen perder dinero. Aquí están las más comunes, explicadas con la lógica de la estrategia básica.</p>

<h2>1. «El seguro te protege»</h2>
<p><strong>En realidad: no tomes nunca el seguro.</strong> El seguro paga 2 a 1 si la carta oculta del crupier vale 10. Para no perder, eso tendría que ocurrir al menos un tercio de las veces, pero en un juego con varias barajas solo ocurre alrededor del 30 %. A la larga pierde dinero, así que la estrategia básica siempre lo rechaza. El pago par cuando tienes blackjack es la misma apuesta. En el <a href="../?lang=es">entrenador</a>, activa el Seguro en Ajustes para practicar cómo rechazarlo durante la Práctica de partida.</p>

<h2>2. «Con 12–16 hay que plantarse porque te puedes pasar»</h2>
<p><strong>En realidad: pide contra un 7 o más del crupier.</strong> Cuando el crupier muestra 7 o más, suele llegar a 17 o más, así que plantarse con 16 o menos casi nunca gana. Pedir pierde menos a la larga, incluso con el riesgo de pasarse. <a href="./hard-hands.html">Estrategia básica para manos duras</a></p>

<h2>3. «Basta con jugar como el crupier y pedir hasta 17»</h2>
<p><strong>En realidad: te deja en desventaja.</strong> Copiar las reglas del crupier no iguala el juego, porque si te pasas primero pierdes aunque el crupier se pase después. Se dice que así la ventaja de la casa ronda el 5 %, mucho peor que con la estrategia básica (alrededor del 0,5 %).</p>

<h2>4. «Separar 10-10 es una oportunidad de ganar dos veces»</h2>
<p><strong>En realidad: no separes nunca 10-10.</strong> 20 es una mano muy fuerte. Separar la cambia por dos manos que pueden ser peores. Plántate, aunque el crupier parezca débil. <a href="./pairs.html">Estrategia básica para parejas</a></p>

<h2>5. «Hay rachas; después de perder seguido toca ganar»</h2>
<p><strong>En realidad: los resultados anteriores no cambian la siguiente mano.</strong> Las rachas de victorias o derrotas no significan nada. Lo único que importa es lo que queda en el sabot, que es lo que sigue el conteo de cartas.</p>

<h2>6. «Un mal jugador en la mesa hace perder a todos»</h2>
<p><strong>En realidad: a la larga no cambia nada.</strong> Pida o no otro jugador, no puedes saber de antemano si la siguiente carta te ayuda o te perjudica. Solo lo parece porque recordamos los momentos dolorosos.</p>

<h2>7. «El blackjack 6 a 5 es casi lo mismo»</h2>
<p><strong>En realidad: es mucho peor.</strong> Cuando un blackjack paga 6 a 5 en lugar de 3 a 2, la ventaja de la casa sube alrededor del 1,4 %, varias veces lo que te ahorra la estrategia básica. Es mejor evitar las mesas 6 a 5.</p>

<h2>8. «Con el sistema de apuestas adecuado se gana»</h2>
<p><strong>En realidad: los sistemas de apuestas no cambian el valor esperado.</strong> Sistemas como doblar la apuesta tras cada derrota (la martingala) parecen ganar a menudo, pero la rara gran pérdida se lleva las ganancias. Ningún patrón de apuestas cambia la desventaja de cada mano. En <a href="./betting-systems.html">Comparar sistemas de apuesta</a> lo comprobamos con una simulación, junto con otros sistemas.</p>

<h2>9. «Con la estrategia básica se gana»</h2>
<p><strong>En realidad: minimiza las pérdidas.</strong> La estrategia básica reduce la ventaja de la casa todo lo posible, pero el casino sigue teniendo una pequeña ventaja, así que no puedes seguir ganando a largo plazo. Disfrútala como aprendizaje y ejercicio mental.</p>

<div class="note">Este sitio es solo para aprendizaje y entretenimiento. No fomenta las apuestas con dinero real.</div>
""")

# ====================================================================== 繁體中文
E["es"]["betting-systems.html"] = ('Comparar sistemas de apuesta', "Martingala, Paroli, D'Alembert, Cocomo, 1-3-2-6 y apuesta fija: cómo funciona cada forma de decidir cuánto apostar, comparada con una simulación de 50.000 jugadores que siguen la estrategia básica.", """
<p class="lead">Hay muchas formas conocidas de cambiar la siguiente apuesta según el resultado anterior, como «doblar después de perder» (sistemas de apuesta). Esta página explica cómo funciona cada una y cómo se comporta, y luego las compara simulando muchos jugadores en las mismas condiciones. En resumen, <strong>la forma de decidir cuánto apostar no cambia la ventaja de la casa; lo único que cambia es cuánto se dispersan los resultados</strong>. Lo que cambia la ventaja de la casa es cómo juegas las manos (la estrategia básica).</p>

<h2>Condiciones</h2>
<p>Cada jugador empieza con 100 unidades y primero apuesta 5 unidades. Todas las manos se juegan con la estrategia básica y con las reglas iniciales del entrenador (6 barajas, S17, doblar tras separar permitido, sin rendición, el blackjack paga 3 a 2, sin seguro). Simulamos 50.000 jugadores que apuestan 200 veces cada uno.</p>
<p>Una mano cuenta como victoria o derrota según si los puntos subieron o bajaron (ganar doblando o con blackjack sigue siendo una victoria). Tras un empate se vuelve a apostar la misma cantidad. Si a un jugador le falta para la siguiente apuesta, apuesta todo lo que le queda, y se detiene al llegar a 0. Si no le alcanza para doblar o separar, juega la mano sin hacerlo (por ejemplo, pide en lugar de doblar).</p>
<p>Las líneas de cada gráfico muestran a 20 de esos jugadores (elegidos de forma pareja desde el mejor resultado hasta el peor, para que la muestra no esté sesgada). La línea de puntos es el 100 inicial, y todos los gráficos usan la misma escala.</p>

<h2>Apuesta fija (siempre la misma cantidad)</h2>
<p><strong>Cómo funciona:</strong> apuesta siempre la misma cantidad (5 unidades), ganes o pierdas.</p>
<p><strong>Cómo se comporta:</strong> es el sistema más sencillo y los puntos se mueven despacio. Tuvo el menor total apostado y la menor cantidad de jugadores que llegaron a 0 de los seis. Pero solo tiene menos dispersión; no es una forma de ganar.</p>
{{sim.chart.flat}}

<h2>Martingala (doblar después de perder)</h2>
<p><strong>Cómo funciona:</strong> tras perder, dobla la siguiente apuesta (5→10→20→40…); tras ganar, vuelve a 5.</p>
<p><strong>Cómo se comporta:</strong> una victoria recupera las pérdidas anteriores, así que muchos jugadores parecen ganar poco a poco. Pero en una racha de derrotas la apuesta crece muy rápido: tras 5 derrotas seguidas la siguiente apuesta es de 80 unidades, que con 100 no se puede cubrir. En el gráfico, líneas que subían caen a 0 de golpe. En el blackjack, perder al doblar o al separar también puede costar el doble de la apuesta.</p>
{{sim.chart.martingale}}

<h2>Paroli (doblar después de ganar)</h2>
<p><strong>Cómo funciona:</strong> tras ganar, dobla la siguiente apuesta (5→10→20). Vuelve a 5 tras 3 victorias seguidas o tras una derrota.</p>
<p><strong>Cómo se comporta:</strong> es lo contrario de la Martingala: una derrota normalmente cuesta solo los primeros 5. A cambio, las grandes ganancias de una racha llegan muy pocas veces.</p>
{{sim.chart.parlay}}

<h2>D'Alembert (subir o bajar un paso)</h2>
<p><strong>Cómo funciona:</strong> tras perder, sube la apuesta 5; tras ganar, bájala 5 (nunca por debajo de los 5 iniciales).</p>
<p><strong>Cómo se comporta:</strong> la apuesta crece más despacio que en la Martingala, así que parece más segura. Pero cuando las derrotas superan a las victorias durante un tiempo, la apuesta va creciendo, y el total apostado fue el mayor de los seis.</p>
{{sim.chart.dalembert}}

<h2>Cocomo (suma de las dos apuestas anteriores)</h2>
<p><strong>Cómo funciona:</strong> tras perder, apuesta la suma de las dos apuestas anteriores (5→5→10→15→25→40…); tras ganar, vuelve a 5.</p>
<p><strong>Cómo se comporta:</strong> la apuesta crece más despacio que en la Martingala. Se pensó para apuestas que pagan 3 a 1; con una victoria normal del blackjack (1 a 1), ganar no siempre recupera todas las pérdidas.</p>
{{sim.chart.cocomo}}

<h2>1-3-2-6 (un orden fijo tras cada victoria)</h2>
<p><strong>Cómo funciona:</strong> tomando la primera apuesta como 1, cambia la apuesta en el orden 1→3→2→6 tras cada victoria (5→15→10→30). Vuelve a 1 tras una derrota o tras 4 victorias seguidas.</p>
<p><strong>Cómo se comporta:</strong> solo gana mucho en una racha de victorias, y mantiene las pérdidas pequeñas, como el Paroli. Las rachas duran poco, así que casi siempre se vuelve a 1 en las primeras apuestas.</p>
{{sim.chart.1326}}

<h2>Comparación</h2>
{{sim.table}}
<p class="sim-note">El neto y lo apostado son promedios por jugador (en unidades). «Ganaron» y «En 0» (llegaron a 0) son porcentajes de jugadores. Lo apostado es la suma de las apuestas iniciales (no incluye lo añadido al doblar o separar). Pérdida = cantidad perdida ÷ total apostado.</p>
<p>Con todos los sistemas, los puntos bajan en promedio. Y la <strong>pérdida sobre el total apostado</strong> es de un {{sim.lossmin}}–{{sim.lossmax}}% aproximadamente en todos, cerca de la ventaja de la casa con la estrategia básica (alrededor del {{sim.edge.basic}}%). En el blackjack los resultados varían mucho de una mano a otra por los dobles y las separaciones, así que las cifras varían un poco por el azar de la simulación. Además, los sistemas que apuestan a menudo todo lo que queda pierden algo más rápido, porque hay más manos en las que no pueden doblar ni separar.</p>
<p>Lo que cambia es la <strong>dispersión</strong>. Con la Martingala y el D'Alembert, los jugadores pasan mucho tiempo «un poco por encima», y más de ellos pierden mucho al final. Con la apuesta fija llegan menos a 0, pero solo porque pierden más despacio.</p>

<h2>Cómo juegas cambia lo rápido que pierdes</h2>
<p>La forma de decidir cuánto apostar no cambia la ventaja de la casa, pero la forma de jugar sí. Mantuvimos la apuesta fija y cambiamos solo la forma de jugar a «jugar como el crupier» (plantarse con 17 o más, sin doblar ni separar nunca).</p>
{{sim.chart.flat_dealer}}
{{sim.table2}}
<p>La pérdida pasó de alrededor del {{sim.loss.flat}}% a alrededor del {{sim.loss.flat_dealer}}%, unas diez veces más. Si juegas como el crupier y te pasas primero, pierdes aunque el crupier se pase después (<a href="./myths.html">Errores y mitos comunes del blackjack</a>). Seguir o no la estrategia básica marca una diferencia mucho mayor que la forma de decidir cuánto apostar.</p>

<h2>El conteo de cartas es otra cosa</h2>
<p>Los sistemas comparados aquí cambian la siguiente apuesta según las victorias y derrotas anteriores. Los resultados anteriores no cambian las probabilidades de la siguiente mano, así que tampoco cambian la ventaja de la casa.</p>
<p>El conteo de cartas, en cambio, usa las cartas ya repartidas para saber qué queda en el sabot, y sube la apuesta cuando las cartas restantes favorecen al jugador. Cuando cambian las cartas restantes, también cambian las probabilidades de la siguiente mano, así que en teoría puede dar ventaja al jugador. Pero contar con precisión es difícil, y la mayoría de los casinos no lo ven con buenos ojos (<a href="./card-counting.html">Introducción al conteo de cartas</a>).</p>

<h2>¿Hay algún sistema recomendable?</h2>
<p>No hay ningún sistema que ayude a ganar. Con todos, cuanto más se juega, más se pierde, según la ventaja de la casa.</p>
<p>Si aun así quieres perder más despacio, estas son las ideas que importan:</p>
<ul>
<li><strong>Jugar con la estrategia básica</strong>: es la forma más importante de perder más despacio (ventaja de la casa alrededor del {{sim.edge.basic}}%; alrededor del {{sim.edge.dealer}}% si juegas como el crupier).</li>
<li><strong>Elegir mesas con buenas reglas</strong>: en una mesa donde el blackjack paga 6 a 5, la ventaja de la casa es alrededor de un 1,4% mayor que con 3 a 2.</li>
<li><strong>Apostar siempre la misma cantidad pequeña</strong>: lo que se pierde es «total apostado × ventaja de la casa», así que cuanto menor es el total apostado, menos se pierde. Los sistemas que suben la apuesta para recuperar pérdidas hacen mayor el total apostado.</li>
<li><strong>Decidir cuándo parar antes de empezar</strong>: decide de antemano tras cuántas manos, o con cuántos puntos, vas a parar.</li>
</ul>

<div class="note">En el <a href="../?lang=es">entrenador</a>, la Práctica de jugadas y la Práctica de partida te permiten comprobar si juegas según la estrategia básica.</div>
""")

HUB_MORE["zh-Hant"] = dict(heading="延伸學習", items={
    "card-counting.html": "Hi-Lo法的算法、真數，以及練習方法",
    "glossary.html": "要牌、軟牌、偷看、牌靴等常見用語的意思",
    "myths.html": "從保險到「16一定停牌」等常見誤解",
    "betting-systems.html": '用模擬比較馬丁格爾策略等決定下注金額的方法'})

E["zh-Hant"]["card-counting.html"] = ("算牌入門（Hi-Lo法）", "21點算牌的基礎：Hi-Lo法怎麼算、流水數與真數、練習方法，以及在賭場要注意的事。", """
<p class="lead">算牌是記錄已經發出的牌，藉此判斷剩下的牌對玩家有利還是不利的方法。本頁介紹最常用的算牌法「Hi-Lo法」的基礎。</p>

<h2>為什麼剩下的牌會有利或不利</h2>
<p>在21點中，發出的牌在重新洗牌前不會放回牌靴，所以剩下的牌的組成會隨著遊戲進行而改變。</p>
<p>剩下的<strong>10、人頭牌與A</strong>越多，對玩家越有利：黑傑克（賠率3比2）更常出現，加倍更容易成功，莊家在16以下補牌時也更容易爆牌。反之，剩下的<strong>2到6</strong>越多，莊家越容易做出17以上，對玩家不利。</p>

<h2>Hi-Lo法的算法</h2>
<p>每看到一張牌，就加上下面的數值。</p>
<div class="table-wrap"><table>
<tr><th>牌</th><th>數值</th></tr>
<tr><td>2、3、4、5、6</td><td>+1</td></tr>
<tr><td>7、8、9</td><td>0</td></tr>
<tr><td>10、J、Q、K、A</td><td>−1</td></tr>
</table></div>
<p>把一副52張牌全部算完，合計一定剛好是0。洗牌後出現的所有牌的合計，稱為<strong>流水數</strong>。</p>
<p>例：出現5、K、3、9、A、6時，就是+1 −1 +1 0 −1 +1，流水數為<strong>+1</strong>。</p>

<h2>真數</h2>
<p>同樣是+6，剩下1副和剩下5副時意義不同。因此要把流水數除以剩餘副數，得到<strong>真數</strong>。</p>
<p>例：流水數+6、剩下3副時，真數為 +6 ÷ 3 = <strong>+2</strong>。真數越高，剩下的牌對玩家越有利。</p>

<h2>算牌的用途</h2>
<ul>
<li><strong>調整下注</strong>：基本做法是真數高時加大下注，低時只下最低注。</li>
<li><strong>改變判斷（指數）</strong>：在某些點數下，和基本策略不同的判斷才是正確的。例如真數在+3以上時買保險。請先熟練基本策略再學。</li>
</ul>

<h2>練習方法</h2>
<ol>
<li><strong>算完一副牌</strong>：一張一張翻開一副牌來算，確認最後是0。熟練後改成一次翻兩張，提升速度。</li>
<li><strong>用互相抵銷的組合來記</strong>：像「5和K」「3和A」這種+1和−1的組合加起來是0。成組來看能算得更快。</li>
<li><strong>在實際牌局中算</strong>：在訓練器的「實戰練習」中，到設定開啟「算牌練習」，每局結束時就能回答流水數，並確認剩餘副數與真數。</li>
</ol>

<h2>在賭場要注意的事</h2>
<ul>
<li>算牌並不違法，但許多賭場並不歡迎。被發現時，可能會被拒絕遊玩或被要求離開。</li>
<li>使用連續洗牌機時，算牌沒有效果。</li>
<li>算牌帶來的優勢很小，短期的輸贏波動非常大。這不是必勝的方法。</li>
</ul>

<div class="note">本站僅以學習與動腦練習的角度介紹算牌，並不鼓勵以真錢賭博。</div>
""")

E["zh-Hant"]["glossary.html"] = ("21點用語集", "整理21點常用用語的意思，從要牌、停牌、加倍等基本動作，到軟牌、偷看、牌靴、滲透率與真數。", """
<p class="lead">依主題整理在21點與基本策略說明中常見的用語。</p>

<h2>玩家的動作</h2>
<dl class="glossary">
<dt>要牌（Hit）</dt><dd>再拿一張牌。</dd>
<dt>停牌（Stand）</dt><dd>不再拿牌，用目前的點數決勝負。</dd>
<dt>加倍（Double down）</dt><dd>把下注加倍，並且只再拿一張牌。</dd>
<dt>分牌（Split）</dt><dd>前兩張牌點數相同時，把它們分成兩手牌，新的一手也下同樣的注。</dd>
<dt>投降（Surrender）</dt><dd>看完前兩張牌後放棄這一局，拿回一半的下注。</dd>
<dt>保險（Insurance）</dt><dd>莊家明牌是A時，為防莊家黑傑克而下的附加注。基本策略的答案永遠是「不買」。</dd>
<dt>等額賠付（Even money）</dt><dd>自己是黑傑克而莊家明牌是A時，當場以1比1收錢。效果和保險相同，所以基本策略不接受。</dd>
</dl>

<h2>手牌與結果</h2>
<dl class="glossary">
<dt>黑傑克（天然21點）</dt><dd>前兩張牌是A加一張10點牌（10、J、Q、K）。通常賠3比2。</dd>
<dt>爆牌（Bust）</dt><dd>點數超過21，當下就輸。</dd>
<dt>和局（Push）</dt><dd>和莊家點數相同，不分勝負。</dd>
<dt>硬牌</dt><dd>沒有A，或A只能算1的手牌。<a href="./hard-hands.html">硬牌的基本策略</a></dd>
<dt>軟牌</dt><dd>A算11也不會爆牌的手牌（例：A+6＝軟17）。<a href="./soft-hands.html">軟牌的基本策略</a></dd>
<dt>對子</dt><dd>前兩張牌點數相同，要判斷是否分牌。<a href="./pairs.html">對子的基本策略</a></dd>
<dt>明牌</dt><dd>莊家正面朝上的牌。基本策略依這張牌來判斷。</dd>
<dt>暗牌</dt><dd>莊家正面朝下的牌。</dd>
</dl>

<h2>規則</h2>
<dl class="glossary">
<dt>S17／H17</dt><dd>莊家軟17停牌是S17，軟17再要牌是H17。<a href="./house-rules.html">賭場規則如何改變基本策略</a></dd>
<dt>DAS（分牌後加倍）</dt><dd>分牌後的手牌也可以加倍的規則。</dd>
<dt>晚投降（LS）</dt><dd>只有在莊家確認沒有黑傑克之後才能投降。</dd>
<dt>偷看（Peek）</dt><dd>莊家明牌是A或10點牌時，先看暗牌確認是否為黑傑克。</dd>
<dt>3比2／6比5</dt><dd>黑傑克的賠率。6比5的牌桌對玩家不利很多。</dd>
<dt>副牌</dt><dd>一副52張的撲克牌。賭場常把4到8副混在一起使用。</dd>
<dt>牌靴（Shoe）</dt><dd>裝著多副牌用來發牌的盒子，有時也指牌堆本身。</dd>
<dt>滲透率（切牌）</dt><dd>重新洗牌前發出的比例。切牌卡常放在大約四分之三的位置。</dd>
</dl>

<h2>策略</h2>
<dl class="glossary">
<dt>基本策略</dt><dd>針對每種手牌與莊家明牌的組合，整理出數學上損失最少的動作。<a href="./guide.html">什麼是基本策略</a></dd>
<dt>莊家優勢</dt><dd>長期來看賭場一方的優勢比例。使用基本策略時，一般認為約在0.5%左右（依規則而異）。</dd>
<dt>Hi-Lo法</dt><dd>最常見的算牌法：2–6為+1、7–9為0、10、人頭牌與A為−1。<a href="./card-counting.html">算牌入門</a></dd>
<dt>流水數</dt><dd>洗牌後出現的牌的數值合計。</dd>
<dt>真數</dt><dd>流水數除以剩餘副數的值。越高對玩家越有利。</dd>
<dt>指數</dt><dd>依點數把基本策略的判斷改成其他判斷的基準值。</dd>
</dl>
""")

E["zh-Hant"]["myths.html"] = ("21點常見錯誤與迷思", "用基本策略的觀點說明21點的常見錯誤與迷思：保險划算嗎？12到16一定要停牌嗎？學莊家打就好嗎？下注法能贏嗎？", """
<p class="lead">21點有很多聽起來有道理、實際上卻讓你吃虧的想法。這裡用基本策略的觀點整理最常見的幾個。</p>

<h2>1. 「買保險比較安心」</h2>
<p><strong>正確是：不買保險。</strong> 保險是莊家暗牌為10點牌時賠2比1的下注。要不虧，暗牌是10點牌的機率至少要三分之一，但多副牌時只有約30%。長期一定吃虧，所以基本策略永遠「不買」。自己是黑傑克時的等額賠付也一樣。 在<a href="../?lang=zh-Hant">訓練器</a>的實戰練習中，只要在設定開啟「保險」，就能在實際的流程中練習拒絕保險。</p>

<h2>2. 「12到16怕爆牌，所以停牌」</h2>
<p><strong>正確是：莊家明牌7以上就要牌。</strong> 莊家明牌7以上時，常會做出17以上，你在16以下停牌幾乎贏不了。即使有爆牌的風險，要牌長期來看損失更少。<a href="./hard-hands.html">硬牌的基本策略</a></p>

<h2>3. 「學莊家一樣打到17就好」</h2>
<p><strong>正確是：會變得不利。</strong> 照莊家的規則打並不會變成五五波，因為玩家先爆牌時，即使莊家之後也爆牌，玩家還是輸。據說這種打法的莊家優勢約在5%左右，比基本策略（約0.5%左右）不利得多。</p>

<h2>4. 「10、10分牌就有兩次贏的機會」</h2>
<p><strong>正確是：10、10不分牌。</strong> 20是非常強的牌。分牌等於丟掉這手強牌，換成兩手可能較弱的牌。即使莊家看起來很弱，也應該停牌。<a href="./pairs.html">對子的基本策略</a></p>

<h2>5. 「有手氣」「連輸之後就會贏」</h2>
<p><strong>正確是：之前的輸贏不會影響下一局。</strong> 連勝或連敗沒有意義。會影響結果的只有剩下的牌的組成，也就是算牌所追蹤的東西。</p>

<h2>6. 「桌上有打得差的人，大家都會輸」</h2>
<p><strong>正確是：長期來看沒有影響。</strong> 別人要不要牌，你無法事先知道下一張牌對你有利還是不利。只是因為我們容易記得吃虧的時候，才會有這種感覺。</p>

<h2>7. 「6比5的賠率也差不多」</h2>
<p><strong>正確是：差很多。</strong> 黑傑克的賠率從3比2變成6比5時，莊家優勢約提高1.4%，是基本策略能減少的好幾倍。最好避開6比5的牌桌。</p>

<h2>8. 「下注方法對了就能贏」</h2>
<p><strong>正確是：下注方法不會改變期望值。</strong> 像輸了就把下注加倍的方法（馬丁格爾法），看起來常常贏，但偶爾發生的大輸會把贏的都吃掉。不管怎麼下注，每一局的不利都不會改變。在<a href="./betting-systems.html">比較下注金額的決定方法</a>中，連同其他方法一起用模擬確認了這一點。</p>

<h2>9. 「用基本策略就能贏」</h2>
<p><strong>正確是：這是把損失降到最低的方法。</strong> 基本策略能把莊家優勢降到最小，但賭場仍保有些微優勢，長期來看無法一直贏。建議當作學習與動腦練習來享受。</p>

<div class="note">本站是以學習與娛樂為目的的資訊網站，並不鼓勵以真錢賭博。</div>
""")

# ====================================================================== 한국어
E["zh-Hant"]["betting-systems.html"] = ('比較下注金額的決定方法', '馬丁格爾策略、帕羅利策略、達朗貝爾策略、可可摩策略、1-3-2-6策略與平注。用照基本策略打的5萬人模擬，比較各種決定下注金額的方法與特點。', """
<p class="lead">「輸了就加倍」這類依照上一局結果改變下一次下注金額的方法（下注系統）有很多種。本頁介紹各種方法的做法與特點，並在相同條件下模擬許多人持續下注的結果來比較。先說結論：<strong>決定下注金額的方法不會改變莊家優勢，改變的只有結果的分散程度</strong>。會改變莊家優勢的，是打法（基本策略）。</p>

<h2>比較的條件</h2>
<p>每人從持有點數100單位開始，第一次下注5單位。全部照基本策略打，規則和訓練器的初始設定相同（6副牌、S17、可分牌後加倍、不可投降、黑傑克賠3比2、不買保險）。我們模擬5萬人各下注200次。</p>
<p>輸贏依那一局點數是增加還是減少來判斷（加倍或黑傑克贏了也只算贏1次）。和局時，下一次仍下注相同金額。點數不夠時就把剩下的全部押上，變成0就結束。要加倍或分牌但點數不夠時，就不加倍或不分牌（例如以要牌代替加倍）。</p>
<p>圖中的線是其中20人的點數變化（從結果最好到最差平均挑選，避免偏向某一邊）。虛線是起始的100，所有圖都使用相同的刻度。</p>

<h2>平注（每次相同金額）</h2>
<p><strong>做法：</strong>不論輸贏，每次都下注相同金額（5單位）。</p>
<p><strong>特點：</strong>最簡單，點數的變化也最平緩。下注總額和變成0的人，都是6種中最少的。但這只是分散程度小，並不是能贏的方法。</p>
{{sim.chart.flat}}

<h2>馬丁格爾策略（輸了就加倍）</h2>
<p><strong>做法：</strong>輸了就把下一次的金額加倍（5→10→20→40…），贏了就回到最初的5。</p>
<p><strong>特點：</strong>只要贏一次就能贏回之前輸的，所以看起來很多人一點一點在增加。但連輸時金額會急速變大，連輸5次後下一次就是80單位，持有100單位無法繼續。圖中原本往右上延伸的線，會一下子掉到0。在21點中，加倍或分牌後輸了，還可能失去下注金額的2倍。</p>
{{sim.chart.martingale}}

<h2>帕羅利策略（贏了就加倍）</h2>
<p><strong>做法：</strong>贏了就把下一次的金額加倍（5→10→20）。連贏3次或輸了就回到5。</p>
<p><strong>特點：</strong>和馬丁格爾策略相反，輸的時候失去的通常只有最初的5。相對地，連勝而大幅增加的機會很少。</p>
{{sim.chart.parlay}}

<h2>達朗貝爾策略（一次增減一格）</h2>
<p><strong>做法：</strong>輸了就把金額加5，贏了就減5（不低於最初的5）。</p>
<p><strong>特點：</strong>金額增加得比馬丁格爾策略平緩，看起來比較安全。但輸比贏多的時間一長，金額就會慢慢變大，下注總額是6種中最多的。</p>
{{sim.chart.dalembert}}

<h2>可可摩策略（前兩次的合計）</h2>
<p><strong>做法：</strong>輸了就押前兩次金額的合計（5→5→10→15→25→40…），贏了就回到5。</p>
<p><strong>特點：</strong>金額增加得比馬丁格爾策略平緩。這原本是用在賠率3倍的下注上的方法，21點一般的贏（增加與下注相同的金額）即使贏了，也不一定能把輸的全部贏回。</p>
{{sim.chart.cocomo}}

<h2>1-3-2-6策略（每贏一次照固定順序）</h2>
<p><strong>做法：</strong>把最初的金額當作1，每贏一次就依 1→3→2→6 的順序改變金額（5→15→10→30）。輸了或連贏4次就回到1。</p>
<p><strong>特點：</strong>只有連勝時才會大幅增加，輸的損失則和帕羅利策略一樣控制得很小。連勝很少持續，所以大多數時候在最初幾次就回到1。</p>
{{sim.chart.1326}}

<h2>一起比較</h2>
{{sim.table}}
<p class="sim-note">收支、下注總額是每人的平均（單位）。增加、變成0是人數的比例。下注總額是每局最初下注金額的合計（不含加倍、分牌時追加的部分）。減少率＝減少的量 ÷ 下注總額。</p>
<p>不論哪種方法，平均下來點數都在減少。而<strong>相對於下注總額的減少率</strong>，每一種都大約是{{sim.lossmin}}～{{sim.lossmax}}%，集中在照基本策略打時的莊家優勢（約{{sim.edge.basic}}%）附近。21點因為有加倍和分牌，每一局結果的幅度很大，所以數字會因模擬的隨機性而稍有上下。另外，常常把剩下的全部押上的方法，無法加倍或分牌的局面比較多，所以會稍微減少得快一點。</p>
<p>不同的是<strong>分散程度</strong>。馬丁格爾策略和達朗貝爾策略「稍微增加」的時間比較長，最後大幅減少的人也比較多。平注變成0的人比較少，但那只是減少得比較慢而已。</p>

<h2>改變打法，減少的速度就會改變</h2>
<p>決定下注金額的方法不會改變莊家優勢，但打法會。我們維持平注，只把打法改成「學莊家打」（17以上停牌，不加倍也不分牌）來計算。</p>
{{sim.chart.flat_dealer}}
{{sim.table2}}
<p>減少率從約{{sim.loss.flat}}%變成約{{sim.loss.flat_dealer}}%，大約是10倍。學莊家打時，自己先爆牌的話，即使莊家之後也爆牌，還是輸（<a href="./myths.html">21點常見錯誤與迷思</a>）。是否照基本策略打，比怎麼決定下注金額的差別大得多。</p>

<h2>算牌是另一回事</h2>
<p>這裡比較的，是依照之前的輸贏改變下一次金額的方法。之前的輸贏不會改變下一局的機率，所以莊家優勢也不會改變。</p>
<p>另一方面，算牌是從已經發出的牌推測剩下牌堆的內容，在對玩家有利時提高金額的方法。剩下的牌改變了，下一局的機率也會改變，所以理論上可以變得有利。不過要一直正確地算牌很難，而且多數賭場並不歡迎（<a href="./card-counting.html">算牌入門</a>）。</p>

<h2>有推薦的方法嗎？</h2>
<p>沒有能幫助你贏的推薦方法。不論哪種方法，玩得越久，就會依莊家優勢減少越多。</p>
<p>如果還是想讓減少得慢一點，重點如下：</p>
<ul>
<li><strong>照基本策略打</strong>：這是讓減少變慢最有效的方法（莊家優勢約{{sim.edge.basic}}%；學莊家打則約{{sim.edge.dealer}}%）。</li>
<li><strong>選擇規則好的牌桌</strong>：黑傑克賠6比5的牌桌，莊家優勢比3比2約高1.4%。</li>
<li><strong>每次下注相同的小金額</strong>：減少的量是「下注總額 × 莊家優勢」，所以下注總額越少，減少的量也越小。為了贏回而提高金額的方法，會讓下注總額變大。</li>
<li><strong>開始前先決定何時停止</strong>：事先決定玩幾局，或點數到多少就停止。</li>
</ul>

<div class="note">在<a href="../?lang=zh-Hant">訓練器</a>的判斷練習與實戰練習中，可以確認自己能不能照基本策略打。</div>
""")

HUB_MORE["ko"] = dict(heading="더 알아보기", items={
    "card-counting.html": "하이로우 방식의 계산법과 트루 카운트, 연습 방법",
    "glossary.html": "히트·소프트 핸드·피크·슈 등 자주 나오는 용어의 뜻",
    "myths.html": "인슈어런스부터 「16은 무조건 스탠드」까지, 흔한 오해",
    "betting-systems.html": '마틴게일 등 베팅 금액을 정하는 방법을 시뮬레이션으로 비교'})

E["ko"]["card-counting.html"] = ("카드 카운팅 입문(하이로우 방식)", "블랙잭 카드 카운팅의 기본. 하이로우 방식의 계산법, 러닝 카운트와 트루 카운트, 연습 방법, 카지노에서 주의할 점을 설명합니다.", """
<p class="lead">카드 카운팅은 이미 나온 카드를 세어서, 남은 카드가 플레이어에게 유리한지 불리한지를 판단하는 방법입니다. 여기서는 가장 널리 쓰이는 「하이로우(Hi-Lo) 방식」의 기본을 소개합니다.</p>

<h2>남은 카드가 유리해지거나 불리해지는 이유</h2>
<p>블랙잭에서는 나온 카드가 다시 섞을 때까지 슈로 돌아가지 않습니다. 그래서 게임이 진행될수록 남은 카드의 구성이 달라집니다.</p>
<p>남은 카드에 <strong>10·그림 카드·A</strong>가 많을수록 플레이어에게 유리합니다. 블랙잭(3대2 배당)이 더 자주 나오고, 더블다운이 성공하기 쉬우며, 딜러가 16 이하에서 카드를 받을 때 버스트하기도 쉬워지기 때문입니다. 반대로 <strong>2~6</strong>이 많이 남아 있으면 딜러가 17 이상을 만들기 쉬워져 플레이어에게 불리합니다.</p>

<h2>하이로우 방식의 계산법</h2>
<p>카드가 나올 때마다 아래 값을 더해 갑니다.</p>
<div class="table-wrap"><table>
<tr><th>카드</th><th>값</th></tr>
<tr><td>2·3·4·5·6</td><td>+1</td></tr>
<tr><td>7·8·9</td><td>0</td></tr>
<tr><td>10·J·Q·K·A</td><td>−1</td></tr>
</table></div>
<p>1덱(52장)을 모두 세면 합계는 정확히 0이 됩니다. 섞은 뒤 나온 모든 카드의 합계를 <strong>러닝 카운트</strong>라고 합니다.</p>
<p>예: 5·K·3·9·A·6이 나오면 +1 −1 +1 0 −1 +1이므로 러닝 카운트는 <strong>+1</strong>입니다.</p>

<h2>트루 카운트</h2>
<p>같은 +6이라도 1덱이 남았을 때와 5덱이 남았을 때는 의미가 다릅니다. 그래서 러닝 카운트를 남은 덱 수로 나눈 <strong>트루 카운트</strong>를 사용합니다.</p>
<p>예: 러닝 카운트가 +6이고 3덱이 남았다면 트루 카운트는 +6 ÷ 3 = <strong>+2</strong>입니다. 트루 카운트가 높을수록 남은 카드가 플레이어에게 유리합니다.</p>

<h2>카운트의 활용</h2>
<ul>
<li><strong>베팅 조절</strong>: 트루 카운트가 높을 때는 베팅을 늘리고, 낮을 때는 최소로 하는 것이 기본입니다.</li>
<li><strong>판단 변경(인덱스)</strong>: 카운트에 따라 기본 전략과 다른 판단이 정답이 되는 경우가 있습니다. 예를 들어 트루 카운트가 +3 이상이면 인슈어런스를 받는 식입니다. 먼저 기본 전략을 완벽하게 익힌 뒤에 배우는 것을 추천합니다.</li>
</ul>

<h2>연습 방법</h2>
<ol>
<li><strong>1덱 세기</strong>: 카드 1덱을 한 장씩 넘기며 세고, 마지막에 0이 되는지 확인합니다. 익숙해지면 두 장씩 넘겨 속도를 높입니다.</li>
<li><strong>서로 상쇄되는 조합으로 익히기</strong>: 「5와 K」「3과 A」처럼 +1과 −1의 조합은 합쳐서 0입니다. 짝으로 보면 더 빨리 셀 수 있습니다.</li>
<li><strong>실제 게임 흐름 속에서 세기</strong>: 트레이너의 「실전 연습」에서 설정의 「카드 카운팅 연습」을 켜면, 판이 끝날 때 러닝 카운트를 답하고 남은 덱 수와 트루 카운트도 확인할 수 있습니다.</li>
</ol>

<h2>카지노에서 주의할 점</h2>
<ul>
<li>카드 카운팅은 불법이 아니지만, 많은 카지노에서 환영받지 못합니다. 들키면 플레이를 거절당하거나 퇴장을 요구받을 수 있습니다.</li>
<li>연속 셔플 기계에서는 카운팅이 소용없습니다.</li>
<li>카운팅으로 얻는 우위는 작고, 단기적인 승패의 기복은 매우 큽니다. 반드시 이기는 방법이 아닙니다.</li>
</ul>

<div class="note">이 사이트는 카운팅을 학습과 두뇌 훈련으로만 소개합니다. 실제 돈을 거는 도박을 권장하지 않습니다.</div>
""")

E["ko"]["glossary.html"] = ("블랙잭 용어집", "블랙잭에서 자주 쓰는 용어의 뜻을 정리했습니다. 히트·스탠드·더블다운 같은 기본부터 소프트 핸드·피크·슈·페너트레이션·트루 카운트까지 설명합니다.", """
<p class="lead">블랙잭과 기본 전략 해설에 자주 나오는 용어를 분야별로 정리했습니다.</p>

<h2>플레이어의 행동</h2>
<dl class="glossary">
<dt>히트(Hit)</dt><dd>카드를 한 장 더 받는 것.</dd>
<dt>스탠드(Stand)</dt><dd>카드를 더 받지 않고 지금 합계로 승부하는 것.</dd>
<dt>더블다운(Double down)</dt><dd>베팅을 두 배로 하고 카드를 딱 한 장만 받는 것.</dd>
<dt>스플릿(Split)</dt><dd>처음 두 장이 같은 숫자일 때 두 개의 손패로 나누는 것. 새 손패에도 같은 금액을 겁니다.</dd>
<dt>서렌더(Surrender)</dt><dd>처음 두 장을 본 뒤 승부를 포기하고 베팅의 절반을 돌려받는 것.</dd>
<dt>인슈어런스(Insurance)</dt><dd>딜러의 업카드가 A일 때, 딜러의 블랙잭에 대비해 거는 보험. 기본 전략에서는 항상 「하지 않는다」가 정답.</dd>
<dt>이븐 머니(Even money)</dt><dd>내가 블랙잭이고 딜러의 업카드가 A일 때, 그 자리에서 1대1 배당을 받는 것. 인슈어런스와 같은 의미이므로 기본 전략에서는 받지 않습니다.</dd>
</dl>

<h2>손패와 결과</h2>
<dl class="glossary">
<dt>블랙잭(내추럴)</dt><dd>처음 두 장이 A와 10점 카드(10·J·Q·K)의 조합. 보통 3대2 배당.</dd>
<dt>버스트(Bust)</dt><dd>합계가 21을 넘는 것. 그 시점에서 패배.</dd>
<dt>푸시(Push)</dt><dd>플레이어와 딜러의 합계가 같아 무승부가 되는 것.</dd>
<dt>하드 핸드</dt><dd>A가 없거나, A를 1로만 셀 수 있는 손패. <a href="./hard-hands.html">하드 핸드의 기본 전략</a></dd>
<dt>소프트 핸드</dt><dd>A를 11로 세어도 버스트하지 않는 손패(예: A+6 = 소프트 17). <a href="./soft-hands.html">소프트 핸드의 기본 전략</a></dd>
<dt>페어</dt><dd>처음 두 장이 같은 숫자인 손패. 스플릿할지 판단합니다. <a href="./pairs.html">페어의 기본 전략</a></dd>
<dt>업카드</dt><dd>딜러의 앞면이 보이는 카드. 기본 전략은 이 카드를 보고 판단합니다.</dd>
<dt>홀카드</dt><dd>딜러의 뒷면으로 놓인 카드.</dd>
</dl>

<h2>규칙</h2>
<dl class="glossary">
<dt>S17 / H17</dt><dd>딜러가 소프트 17에서 스탠드하는 규칙이 S17, 한 장 더 받는 규칙이 H17. <a href="./house-rules.html">하우스 룰에 따라 달라지는 기본 전략</a></dd>
<dt>DAS(스플릿 후 더블)</dt><dd>스플릿한 뒤의 손패에서도 더블다운할 수 있는 규칙.</dd>
<dt>레이트 서렌더(LS)</dt><dd>딜러가 블랙잭인지 확인한 뒤에만 할 수 있는 서렌더.</dd>
<dt>피크(Peek)</dt><dd>딜러의 업카드가 A나 10점 카드일 때, 홀카드로 블랙잭인지 먼저 확인하는 것.</dd>
<dt>3대2 / 6대5</dt><dd>블랙잭의 배당. 6대5 테이블은 플레이어에게 훨씬 불리합니다.</dd>
<dt>덱</dt><dd>트럼프 카드 1벌(52장). 카지노에서는 4~8덱을 섞어 쓰는 경우가 많습니다.</dd>
<dt>슈(Shoe)</dt><dd>여러 덱을 넣고 카드를 나누어 주기 위한 상자. 카드 더미 자체를 가리키기도 합니다.</dd>
<dt>페너트레이션(컷)</dt><dd>다시 섞기 전까지 나누어 주는 비율. 카드 더미의 약 4분의 3 위치에 컷 카드를 넣는 경우가 많습니다.</dd>
</dl>

<h2>전략</h2>
<dl class="glossary">
<dt>기본 전략(베이직 스트래티지)</dt><dd>손패와 딜러 업카드의 조합마다 수학적으로 손실이 가장 적은 행동을 정리한 것. <a href="./guide.html">기본 전략이란</a></dd>
<dt>하우스 엣지</dt><dd>장기적으로 본 카지노 측의 우위 비율. 기본 전략을 쓰면 약 0.5% 안팎까지 낮아진다고 합니다(규칙에 따라 다름).</dd>
<dt>하이로우(Hi-Lo) 방식</dt><dd>2~6은 +1, 7~9는 0, 10·그림 카드·A는 −1로 세는 대표적인 카운팅 방법. <a href="./card-counting.html">카드 카운팅 입문</a></dd>
<dt>러닝 카운트</dt><dd>섞은 뒤 나온 카드 값의 합계.</dd>
<dt>트루 카운트</dt><dd>러닝 카운트를 남은 덱 수로 나눈 값. 높을수록 플레이어에게 유리.</dd>
<dt>인덱스</dt><dd>카운트에 따라 기본 전략과 다른 판단으로 바꾸는 기준값.</dd>
</dl>
""")

E["ko"]["myths.html"] = ("블랙잭의 흔한 실수와 미신", "블랙잭의 흔한 실수와 미신을 기본 전략의 관점에서 설명합니다. 인슈어런스는 이득인지, 12~16은 무조건 스탠드인지, 딜러처럼 하면 되는지, 베팅 방법으로 이길 수 있는지 알아봅니다.", """
<p class="lead">블랙잭에는 그럴듯하게 들리지만 실제로는 손해를 보는 생각이 많습니다. 대표적인 것들을 기본 전략의 관점에서 정리했습니다.</p>

<h2>1. 「인슈어런스를 걸면 안심」</h2>
<p><strong>정답: 인슈어런스는 걸지 않는다.</strong> 인슈어런스는 딜러의 홀카드가 10점 카드이면 2대1로 지급되는 베팅입니다. 손해를 보지 않으려면 홀카드가 10점 카드일 확률이 3분의 1 이상이어야 하지만, 여러 덱을 쓰는 게임에서는 약 30%밖에 되지 않습니다. 장기적으로 반드시 손해이므로 기본 전략에서는 항상 「하지 않는다」가 정답입니다. 내가 블랙잭일 때의 이븐 머니도 마찬가지입니다. <a href="../?lang=ko">트레이너</a>의 실전 연습에서 설정의 「인슈어런스」를 켜면, 실제 흐름 속에서 거절하는 연습을 할 수 있습니다.</p>

<h2>2. 「12~16은 버스트가 무서우니 스탠드」</h2>
<p><strong>정답: 딜러의 업카드가 7 이상이면 히트.</strong> 딜러가 7 이상을 보여 줄 때는 17 이상을 만드는 경우가 많아서, 16 이하로 스탠드해도 거의 이기지 못합니다. 버스트 위험이 있더라도 히트하는 편이 장기적으로 손해가 적습니다. <a href="./hard-hands.html">하드 핸드의 기본 전략</a></p>

<h2>3. 「딜러처럼 17까지 히트하면 된다」</h2>
<p><strong>정답: 불리해진다.</strong> 딜러와 같은 규칙으로 해도 대등해지지 않습니다. 플레이어가 먼저 버스트하면 딜러가 나중에 버스트해도 지기 때문입니다. 이 방법의 하우스 엣지는 약 5% 안팎이라고 하며, 기본 전략(약 0.5% 안팎)보다 훨씬 불리합니다.</p>

<h2>4. 「10·10은 나눠서 두 번 이길 기회」</h2>
<p><strong>정답: 10·10은 스플릿하지 않는다.</strong> 20은 매우 강한 손패입니다. 나누면 그 강한 20을 버리고 약할 수도 있는 손패 두 개를 만드는 셈입니다. 딜러가 약해 보여도 스탠드가 정답입니다. <a href="./pairs.html">페어의 기본 전략</a></p>

<h2>5. 「흐름이 있다」「계속 졌으니 다음엔 이긴다」</h2>
<p><strong>정답: 이전의 승패는 다음 결과에 영향을 주지 않는다.</strong> 연승이나 연패에는 의미가 없습니다. 영향을 주는 것은 남은 카드의 구성(카운팅으로 알 수 있는 것)뿐입니다.</p>

<h2>6. 「서툰 플레이어가 있으면 테이블 전체가 진다」</h2>
<p><strong>정답: 장기적으로는 영향이 없다.</strong> 다른 사람이 히트하든 말든, 다음 카드가 나에게 유리할지 불리할지는 미리 알 수 없습니다. 손해 본 장면만 기억에 남기 때문에 그렇게 느껴질 뿐입니다.</p>

<h2>7. 「6대5 배당이라도 큰 차이는 없다」</h2>
<p><strong>정답: 큰 차이가 있다.</strong> 블랙잭 배당이 3대2에서 6대5가 되면 하우스 엣지가 약 1.4% 올라갑니다. 기본 전략으로 줄일 수 있는 양의 몇 배나 되므로 6대5 테이블은 피하는 것이 현명합니다.</p>

<h2>8. 「베팅 방법을 잘 짜면 이길 수 있다」</h2>
<p><strong>정답: 베팅 방법으로 기댓값은 바뀌지 않는다.</strong> 지면 베팅을 두 배로 늘리는 방법(마틴게일법) 등은 이기는 횟수가 늘어난 것처럼 보여도, 드물게 일어나는 큰 패배로 모두 잃게 됩니다. 어떤 베팅 방법이든 한 판마다의 불리함은 바뀌지 않습니다. <a href="./betting-systems.html">베팅 금액을 정하는 방법 비교</a>에서 다른 방법과 함께 시뮬레이션으로 확인했습니다.</p>

<h2>9. 「기본 전략을 쓰면 이긴다」</h2>
<p><strong>정답: 손실을 최소로 하는 방법.</strong> 기본 전략은 하우스 엣지를 최대한 작게 하는 방법입니다. 그래도 카지노 측이 약간 유리하므로 장기적으로 계속 이길 수는 없습니다. 학습과 두뇌 훈련으로 즐기는 것을 추천합니다.</p>

<div class="note">이 사이트는 학습·오락 목적의 정보 사이트입니다. 실제 돈을 거는 도박을 권장하지 않습니다.</div>
""")

E["ko"]["betting-systems.html"] = ('베팅 금액을 정하는 방법 비교', '마틴게일, 파롤리, 달랑베르, 코코모, 1-3-2-6, 플랫 베팅. 베팅 금액을 정하는 방법별로 하는 법과 특징을, 기본 전략대로 플레이한 5만 명분의 시뮬레이션으로 비교합니다.', """
<p class="lead">「지면 두 배」처럼 앞의 결과에 따라 다음 베팅 금액을 바꾸는 방법(베팅 시스템)이 여러 가지 알려져 있습니다. 여기서는 각각의 하는 법과 특징을 소개하고, 같은 조건으로 계속 베팅하면 어떻게 되는지 계산해서 비교합니다. 결론부터 말하면, <strong>베팅 금액을 정하는 방법으로는 하우스 엣지가 변하지 않고, 변하는 것은 결과의 흩어짐뿐</strong>입니다. 하우스 엣지를 바꾸는 것은 플레이 방법(기본 전략) 쪽입니다.</p>

<h2>비교한 조건</h2>
<p>보유 점수 100단위에서 시작해 첫 번째는 5단위를 겁니다. 모두 기본 전략대로 플레이하며, 규칙은 트레이너의 초기 설정과 같습니다(6덱, S17, 스플릿 후 더블다운 가능, 서렌더 불가, 블랙잭 배당 3대2, 인슈어런스는 하지 않음). 5만 명이 각각 200번 건다고 계산했습니다.</p>
<p>승패는 그 판에서 점수가 늘었는지 줄었는지로 정합니다(더블다운이나 블랙잭으로 이겨도 1승입니다). 푸시(무승부)일 때는 다음에도 같은 금액을 겁니다. 점수가 모자라면 남은 것을 전부 걸고, 0이 되면 거기서 끝입니다. 더블다운이나 스플릿에 더할 점수가 모자라면, 하지 않고 플레이합니다(더블다운 대신 히트 등).</p>
<p>그래프의 선은 그중 20명의 점수 변화입니다(결과가 좋은 사람부터 나쁜 사람까지 치우치지 않게 골랐습니다). 점선이 시작의 100이고, 그래프는 모두 같은 눈금입니다.</p>

<h2>플랫 베팅(매번 같은 금액)</h2>
<p><strong>하는 법:</strong> 이기든 지든 매번 같은 금액(5단위)을 겁니다.</p>
<p><strong>특징:</strong> 가장 단순하고 점수의 움직임이 완만합니다. 건 금액 합계도, 0이 된 사람도 6가지 중 가장 적었습니다. 다만 흩어짐이 작을 뿐, 이길 수 있는 방법은 아닙니다.</p>
{{sim.chart.flat}}

<h2>마틴게일(지면 두 배)</h2>
<p><strong>하는 법:</strong> 지면 다음은 두 배의 금액(5→10→20→40…), 이기면 처음의 5로 돌아갑니다.</p>
<p><strong>특징:</strong> 한 번 이기면 그때까지 진 것을 되찾을 수 있어서, 조금씩 느는 사람이 많아 보입니다. 하지만 연패가 이어지면 금액이 급격히 커져서, 5번 연속으로 지면 다음은 80단위로 보유 점수 100으로는 계속할 수 없습니다. 그래프에서는 오른쪽 위로 뻗던 선이 한꺼번에 0까지 떨어집니다. 블랙잭에서는 더블다운이나 스플릿으로 지면 건 금액의 두 배를 잃기도 합니다.</p>
{{sim.chart.martingale}}

<h2>파롤리(이기면 두 배)</h2>
<p><strong>하는 법:</strong> 이기면 다음은 두 배의 금액으로 합니다(5→10→20). 3연승하거나 지면 5로 돌아갑니다.</p>
<p><strong>특징:</strong> 마틴게일의 반대로, 질 때 잃는 것은 보통 처음의 5뿐입니다. 그 대신 연승으로 크게 느는 경우는 아주 적습니다.</p>
{{sim.chart.parlay}}

<h2>달랑베르(한 단계씩 증감)</h2>
<p><strong>하는 법:</strong> 지면 베팅 금액을 5 늘리고, 이기면 5 줄입니다(처음의 5보다 내리지 않습니다).</p>
<p><strong>특징:</strong> 마틴게일보다 금액이 완만하게 늘어서 안전해 보입니다. 하지만 지는 쪽이 이기는 쪽보다 많은 시간이 이어지면 금액이 조금씩 커져서, 건 금액의 합계는 6가지 중 가장 많았습니다.</p>
{{sim.chart.dalembert}}

<h2>코코모(앞의 2번의 합계)</h2>
<p><strong>하는 법:</strong> 지면 앞의 2번 금액을 더한 금액을 겁니다(5→5→10→15→25→40…). 이기면 5로 돌아갑니다.</p>
<p><strong>특징:</strong> 마틴게일보다 완만하게 금액이 늘어납니다. 원래는 배당이 3배인 베팅에 쓰이는 방법으로, 블랙잭의 보통 승리(건 금액만큼 늘어남)로는 이겨도 진 것을 전부 되찾지 못할 때가 있습니다.</p>
{{sim.chart.cocomo}}

<h2>1-3-2-6(이길 때마다 정해진 순서)</h2>
<p><strong>하는 법:</strong> 처음 금액을 1로 하고, 이길 때마다 1→3→2→6 순서로 금액을 바꿉니다(5→15→10→30). 지거나 4번 연속으로 이기면 1로 돌아갑니다.</p>
<p><strong>특징:</strong> 연승했을 때만 크게 늘고, 질 때의 손해는 파롤리처럼 작게 억제하는 방법입니다. 연승은 그리 이어지지 않아서, 대부분은 처음 몇 번 안에 1로 돌아갑니다.</p>
{{sim.chart.1326}}

<h2>한꺼번에 비교</h2>
{{sim.table}}
<p class="sim-note">수지·건 금액 합계는 1인당 평균(단위). 늘어남·0이 됨은 사람의 비율. 건 금액 합계는 처음에 건 금액의 합계(더블다운·스플릿으로 더한 금액은 넣지 않음). 감소율＝줄어든 양 ÷ 건 금액 합계.</p>
<p>어떤 방법이든 평균적으로 점수는 줄어듭니다. 그리고 <strong>건 금액 합계에 대한 감소율</strong>은 모두 약 {{sim.lossmin}}~{{sim.lossmax}}%로, 기본 전략대로 플레이했을 때의 하우스 엣지(약 {{sim.edge.basic}}%) 근처에 모여 있습니다. 블랙잭은 더블다운과 스플릿이 있어서 한 판마다 결과의 폭이 크기 때문에, 시뮬레이션의 무작위성으로 조금 오르내립니다. 또 남은 것을 전부 거는 경우가 많은 방법은, 더블다운이나 스플릿을 할 수 없는 경우가 늘어나는 만큼 조금 더 줄어들기 쉽습니다.</p>
<p>다른 것은 <strong>흩어짐</strong>입니다. 마틴게일이나 달랑베르는 「조금 늘어난」 시간이 긴 만큼, 마지막에 크게 줄어드는 사람이 많아집니다. 플랫 베팅은 0이 되는 사람이 적지만, 그것은 줄어드는 속도가 완만할 뿐입니다.</p>

<h2>플레이 방법을 바꾸면 줄어드는 속도가 바뀐다</h2>
<p>베팅 금액을 정하는 방법으로는 하우스 엣지가 변하지 않지만, 플레이 방법으로는 변합니다. 같은 플랫 베팅으로, 플레이 방법만 「딜러와 같은 플레이」(17 이상에서 스탠드, 더블다운·스플릿은 하지 않음)로 바꿔서 계산했습니다.</p>
{{sim.chart.flat_dealer}}
{{sim.table2}}
<p>감소율은 약 {{sim.loss.flat}}%에서 약 {{sim.loss.flat_dealer}}%로, 약 10배가 되었습니다. 딜러와 같은 플레이에서는 자신이 먼저 버스트하면, 그 뒤 딜러가 버스트해도 지기 때문입니다(<a href="./myths.html">블랙잭의 흔한 실수와 미신</a>). 기본 전략대로 플레이하는지는, 베팅 금액을 어떻게 정하는지보다 훨씬 큰 차이가 됩니다.</p>

<h2>카드 카운팅은 다른 이야기</h2>
<p>여기서 비교한 것은 앞의 승패로 다음 금액을 바꾸는 방법입니다. 앞의 승패는 다음 판의 확률을 바꾸지 않으므로, 하우스 엣지도 변하지 않습니다.</p>
<p>한편 카드 카운팅은 이미 나온 카드로 남은 슈의 내용을 읽고, 플레이어에게 유리할 때 금액을 늘리는 방법입니다. 남은 카드가 바뀌면 다음 판의 확률도 바뀌므로, 이론상으로는 유리하게 만들 수 있습니다. 다만 정확하게 계속 세기는 어렵고, 많은 카지노에서 환영받지 못합니다(<a href="./card-counting.html">카드 카운팅 입문</a>).</p>

<h2>추천하는 방법이 있을까?</h2>
<p>이기기 위해 추천하는 방법은 없습니다. 어떤 방법이든 오래 계속할수록 하우스 엣지만큼 줄어듭니다.</p>
<p>그래도 줄어드는 속도를 작게 하고 싶다면, 생각할 점은 다음과 같습니다.</p>
<ul>
<li><strong>기본 전략대로 플레이한다</strong>: 줄어드는 속도를 작게 하는 가장 큰 방법입니다(하우스 엣지 약 {{sim.edge.basic}}%. 딜러와 같은 플레이는 약 {{sim.edge.dealer}}%).</li>
<li><strong>규칙이 좋은 테이블을 고른다</strong>: 블랙잭 배당이 6대5인 테이블은 3대2보다 하우스 엣지가 약 1.4% 높습니다.</li>
<li><strong>같은 작은 금액으로 건다</strong>: 줄어드는 양은 「건 금액 합계 × 하우스 엣지」이므로, 건 금액 합계가 적을수록 줄어드는 양도 작아집니다. 진 것을 되찾으려고 금액을 올리는 방법은 건 금액 합계를 크게 합니다.</li>
<li><strong>그만둘 지점을 먼저 정한다</strong>: 몇 판에서, 또는 점수가 얼마가 되면 그만둘지를 시작하기 전에 정해 둡니다.</li>
</ul>

<div class="note"><a href="../?lang=ko">트레이너</a>의 판단 연습과 실전 연습에서 기본 전략대로 플레이할 수 있는지 확인할 수 있습니다.</div>
""")
