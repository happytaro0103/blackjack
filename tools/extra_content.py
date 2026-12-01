# 「さらに学ぶ」記事（カウンティング入門・用語集・よくある間違いと迷信）の本文
# E[lang][ファイル名] = (タイトル, 説明, 本文HTML)。簡体字（zh-Hans）は繁体字から変換する
# HUB_MORE[lang] = 攻略ガイドの目次ページに載せる見出しと、各記事の短い説明
E = {"ja": {}, "en": {}, "es": {}, "zh-Hant": {}, "ko": {}}
HUB_MORE = {}

# ====================================================================== 日本語
HUB_MORE["ja"] = dict(heading="さらに学ぶ", items={
    "card-counting.html": "ハイ・ロー法の数え方とトゥルーカウント、練習方法",
    "glossary.html": "ヒット・ソフト・ピーク・シューなど、よく出てくる用語の意味",
    "myths.html": "インシュランスや「16はスタンド」など、よくある誤解"})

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
<li>毎回カードを混ぜる機械（連続シャッフル機）や、毎回混ぜ直すオンラインのブラックジャックでは、カウンティングは役に立ちません。</li>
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
<p><strong>正しくは: 賭け方で期待値は変わらない。</strong> 負けたら賭け金を倍にする方法（マーチンゲール法）などは、勝つ回数が増えたように見えても、まれに起きる大きな負けで取り返されます。どんな賭け方でも、1回ごとの不利さは変わりません。</p>

<h2>9. 「基本戦略を使えば勝てる」</h2>
<p><strong>正しくは: 損を最小にする方法。</strong> 基本戦略は、ハウスエッジをできるだけ小さくするための方法です。それでもわずかにカジノ側が有利なので、長い目で見れば勝ち続けることはできません。学習や頭の体操として楽しむのがおすすめです。</p>

<div class="note">当サイトは学習・娯楽目的の情報サイトです。実際の金銭を賭けるギャンブルを推奨するものではありません。</div>
""")

# ====================================================================== English
HUB_MORE["en"] = dict(heading="Learn more", items={
    "card-counting.html": "How the Hi-Lo count works, the true count, and how to practice",
    "glossary.html": "What hit, soft hand, peek, shoe and other common terms mean",
    "myths.html": "Common misconceptions, from insurance to \"always stand on 16\""})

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
<li>Counting does not help with continuous shuffling machines or online blackjack that reshuffles every hand.</li>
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
<p><strong>In fact: betting systems do not change the expected value.</strong> Systems like doubling after every loss (the Martingale) seem to win often, but the rare big loss wipes out the gains. No betting pattern changes the disadvantage of each hand.</p>

<h2>9. "Basic strategy wins"</h2>
<p><strong>In fact: it minimizes losses.</strong> Basic strategy makes the house edge as small as possible, but the casino still keeps a small advantage, so you cannot keep winning over the long run. Enjoy it as learning and mental exercise.</p>

<div class="note">This site is for learning and entertainment only. It does not encourage gambling with real money.</div>
""")

# ====================================================================== Español
HUB_MORE["es"] = dict(heading="Aprende más", items={
    "card-counting.html": "Cómo funciona el conteo Hi-Lo, el conteo real y cómo practicar",
    "glossary.html": "Qué significan pedir, mano blanda, peek, sabot y otros términos",
    "myths.html": "Errores frecuentes, desde el seguro hasta «plantarse siempre con 16»"})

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
<li>El conteo no sirve con barajadoras continuas ni en el blackjack en línea que baraja en cada mano.</li>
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
<p><strong>En realidad: los sistemas de apuestas no cambian el valor esperado.</strong> Sistemas como doblar la apuesta tras cada derrota (la martingala) parecen ganar a menudo, pero la rara gran pérdida se lleva las ganancias. Ningún patrón de apuestas cambia la desventaja de cada mano.</p>

<h2>9. «Con la estrategia básica se gana»</h2>
<p><strong>En realidad: minimiza las pérdidas.</strong> La estrategia básica reduce la ventaja de la casa todo lo posible, pero el casino sigue teniendo una pequeña ventaja, así que no puedes seguir ganando a largo plazo. Disfrútala como aprendizaje y ejercicio mental.</p>

<div class="note">Este sitio es solo para aprendizaje y entretenimiento. No fomenta las apuestas con dinero real.</div>
""")

# ====================================================================== 繁體中文
HUB_MORE["zh-Hant"] = dict(heading="延伸學習", items={
    "card-counting.html": "Hi-Lo法的算法、真數，以及練習方法",
    "glossary.html": "要牌、軟牌、偷看、牌靴等常見用語的意思",
    "myths.html": "從保險到「16一定停牌」等常見誤解"})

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
<li>使用連續洗牌機，或每局都重新洗牌的線上21點，算牌沒有效果。</li>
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
<p><strong>正確是：下注方法不會改變期望值。</strong> 像輸了就把下注加倍的方法（馬丁格爾法），看起來常常贏，但偶爾發生的大輸會把贏的都吃掉。不管怎麼下注，每一局的不利都不會改變。</p>

<h2>9. 「用基本策略就能贏」</h2>
<p><strong>正確是：這是把損失降到最低的方法。</strong> 基本策略能把莊家優勢降到最小，但賭場仍保有些微優勢，長期來看無法一直贏。建議當作學習與動腦練習來享受。</p>

<div class="note">本站是以學習與娛樂為目的的資訊網站，並不鼓勵以真錢賭博。</div>
""")

# ====================================================================== 한국어
HUB_MORE["ko"] = dict(heading="더 알아보기", items={
    "card-counting.html": "하이로우 방식의 계산법과 트루 카운트, 연습 방법",
    "glossary.html": "히트·소프트 핸드·피크·슈 등 자주 나오는 용어의 뜻",
    "myths.html": "인슈어런스부터 「16은 무조건 스탠드」까지, 흔한 오해"})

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
<li>연속 셔플 기계나 매 판 다시 섞는 온라인 블랙잭에서는 카운팅이 소용없습니다.</li>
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
<p><strong>정답: 베팅 방법으로 기댓값은 바뀌지 않는다.</strong> 지면 베팅을 두 배로 늘리는 방법(마틴게일법) 등은 이기는 횟수가 늘어난 것처럼 보여도, 드물게 일어나는 큰 패배로 모두 잃게 됩니다. 어떤 베팅 방법이든 한 판마다의 불리함은 바뀌지 않습니다.</p>

<h2>9. 「기본 전략을 쓰면 이긴다」</h2>
<p><strong>정답: 손실을 최소로 하는 방법.</strong> 기본 전략은 하우스 엣지를 최대한 작게 하는 방법입니다. 그래도 카지노 측이 약간 유리하므로 장기적으로 계속 이길 수는 없습니다. 학습과 두뇌 훈련으로 즐기는 것을 추천합니다.</p>

<div class="note">이 사이트는 학습·오락 목적의 정보 사이트입니다. 실제 돈을 거는 도박을 권장하지 않습니다.</div>
""")
