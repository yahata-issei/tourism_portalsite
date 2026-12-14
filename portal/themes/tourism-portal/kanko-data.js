/* =========================================
   鳥栖市 観光名所データ（「あそぼーさが」掲載スポット＋御手水の滝）
   ※ 写真を差し替える場合は各スポットの image のURLやパスを変更してください
========================================= */
const TOSU_SPOTS = [
  {
    id: 1,
    name: "鳥栖プレミアム・アウトレット",
    area: "鳥栖市弥生が丘8-1",
    category: "ショッピング・グルメ",
    image: "https://images.unsplash.com/photo-1555529669-e69e7aa0ba9a?auto=format&fit=crop&w=1000&q=80",
    summary: "爽やかなカリフォルニア州南部の美しい街並みをイメージした、九州を代表するアウトレットモール。",
    description: "国内外の著名ブランド約170店舗が軒を連ねる開放感あふれるアウトレットセンターです。鳥栖ICから車で約5分とアクセス抜群で、ファッションから雑貨、九州ならではのグルメまで一日中楽しめます。",
    highlights: [
      "約170の国内外人気ブランドが集結する九州最大級のアウトレット",
      "ヤシの木と白壁が映えるリゾート感あふれるオープンモール設計",
      "高速バス・JR鳥栖駅からの路線バスも充実し車なしでも快適アクセス"
    ],
    hours: "10:00〜20:00（季節により変動あり）",
    holiday: "年1回（2月第3木曜日）",
    price: "入場無料",
    access: "JR鳥栖駅から路線バスで約15分／長崎自動車道 鳥栖ICから車で約5分",
    reserveLabel: "公式クーポン・バスツアー予約サイトへ",
    reserveUrl: "https://www.premiumoutlets.co.jp/tosu/",
    asoboUrl: "https://www.asobo-saga.jp/spots/detail/13"
  },
  {
    id: 2,
    name: "御船山・四阿屋神社と四阿屋遊泳場",
    area: "鳥栖市牛原町",
    category: "自然・避暑地・神社",
    image: "https://images.unsplash.com/photo-1441974231531-c6227db76b6e?auto=format&fit=crop&w=1000&q=80",
    summary: "九千部山麓の清流と深い緑に包まれた涼スポット。夏は天然の河川プールとして多くの家族連れで賑わいます。",
    description: "縁結びや安産の神様として親しまれる四阿屋（あずまや）神社の境内を流れる清流を利用した自然豊かな遊泳場です。春の新緑、夏の川遊び、秋の紅葉と四季折々の渓谷美を堪能できます。",
    highlights: [
      "清らかな渓流をせき止めて作られる夏の人気スポット「四阿屋遊泳場」",
      "縁結びの御神木「縁結びの梛（なぎ）」がある歴史ある四阿屋神社",
      "マイナスイオンたっぷりの遊歩道散策と紅葉狩り"
    ],
    hours: "参拝自由（四阿屋遊泳場は7月中旬〜8月下旬の夏季営業）",
    holiday: "無休（遊泳場は夏季限定）",
    price: "無料（夏季駐車場は一部有料期間あり）",
    access: "JR鳥栖駅から車で約15分／鳥栖ICから車で約20分",
    reserveLabel: "周辺キャンプ・体験アクティビティを予約する",
    reserveUrl: "https://www.jalan.net/kankou/spt_41203ab2040005926/",
    asoboUrl: "https://www.asobo-saga.jp/"
  },
  {
    id: 3,
    name: "中冨記念くすり博物館",
    area: "鳥栖市神辺町288-1",
    category: "歴史・文化・体験",
    image: "https://images.unsplash.com/photo-1584308666744-24d5c474f2ae?auto=format&fit=crop&w=1000&q=80",
    summary: "「田代売薬」の歴史を今に伝える全国でも珍しい薬の博物館。19世紀末のイギリスの薬局を丸ごと移設展示。",
    description: "江戸時代から続く「田代売薬」の伝統と世界の薬の歴史を学べる博物館です。館内にはロンドンで実際に営業していた19世紀末の薬局が移設再現されており、隣接する薬木薬草園では約350種類の薬草を観察できます。",
    highlights: [
      "19世紀末のロンドン「アルバン・アトキン薬局」の実物移設展示",
      "江戸時代の配置売薬の道具や製薬機械の貴重な資料群",
      "約350種の薬木・薬草が育つ美しい庭園の散策"
    ],
    hours: "10:00〜17:00（入館は16:30まで）",
    holiday: "月曜日（祝日の場合は翌日）、年末年始",
    price: "一般 300円 / 高大生 200円 / 小中生 100円",
    access: "JR鳥栖駅から車で約10分／九州新幹線 新鳥栖駅から車で約8分",
    reserveLabel: "入館チケット・団体見学の予約案内へ",
    reserveUrl: "https://nakatomi-museum.or.jp/",
    asoboUrl: "https://www.asobo-saga.jp/spots/detail/14"
  },
  {
    id: 4,
    name: "大興善寺（つつじ寺）",
    area: "基山町園部（鳥栖エリア隣接名所）",
    category: "花の名所・寺院",
    image: "https://images.unsplash.com/photo-1528360983277-13d401cdc186?auto=format&fit=crop&w=1000&q=80",
    summary: "「つつじ寺」の名で親しまれる天台宗の古刹。春は約5万本のつつじ、秋は色鮮やかな紅葉が山肌を彩ります。",
    description: "奈良時代に行基によって開かれたと伝わる歴史ある寺院です。契山（ちぎりやま）の麓に広がる広大な契園では、4月中旬〜5月上旬にかけて約5万本のつつじが咲き誇り、「恋人の聖地」にも選定されています。",
    highlights: [
      "山の斜面一帯をピンクや白に染め上げる約5万本のつつじ",
      "秋の紅葉シーズンに開催される幻想的なライトアップ",
      "茅葺き屋根の本堂と緑豊かな契園の静謐な佇まい"
    ],
    hours: "8:30〜17:30（季節により変動）",
    holiday: "無休",
    price: "大人 600円 / 小中学生 300円（つつじ・紅葉シーズン料金）",
    access: "JR鳥栖駅から車で約15分／JR基山駅から臨時バス運行（シーズン中）",
    reserveLabel: "拝観・季節限定ツアーの予約ページへ",
    reserveUrl: "https://daikouzenji.com/",
    asoboUrl: "https://www.asobo-saga.jp/"
  },
  {
    id: 5,
    name: "田代公園・朝日山公園",
    area: "鳥栖市村田町・儀徳町",
    category: "公園・桜・展望",
    image: "https://images.unsplash.com/photo-1522383225653-ed111181a951?auto=format&fit=crop&w=1000&q=80",
    summary: "春は桜の名所として賑わう市民の憩いの場。朝日山公園の山頂からは筑紫平野や九州新幹線を一望できます。",
    description: "鳥栖市街地を見下ろす小高い丘にある朝日山公園は、春には約500本の桜が咲き誇る人気のお花見スポットです。山頂展望広場からは佐賀平野や久留米方面まで360度のパノラマが広がります。",
    highlights: [
      "山頂展望広場から望む筑紫平野と鉄道の街・鳥栖のパノラマビュー",
      "春には約500本のソメイヨシノが彩るお花見スポット",
      "大型遊具や散策路が整備されファミリーでのピクニックに最適"
    ],
    hours: "24時間開放",
    holiday: "無休",
    price: "入園無料",
    access: "九州新幹線 新鳥栖駅から徒歩約15分／JR鳥栖駅から車で約10分",
    reserveLabel: "鳥栖市周辺の宿泊・レンタカーを予約する",
    reserveUrl: "https://travel.rakuten.co.jp/",
    asoboUrl: "https://www.asobo-saga.jp/"
  },
  {
    id: 6,
    name: "駅前不動産スタジアム（サガン鳥栖ホーム）",
    area: "鳥栖市京町812",
    category: "スポーツ・観戦",
    image: "https://images.unsplash.com/photo-1508098682722-e99c43a406b2?auto=format&fit=crop&w=1000&q=80",
    summary: "JR鳥栖駅から徒歩約3分！ピッチと観客席の距離が極めて近い日本屈指の臨場感を誇るサッカー専用スタジアム。",
    description: "Jリーグ「サガン鳥栖」のホームスタジアムです。駅前の歩道橋を渡ってすぐという抜群の立地に加え、屋根付きのスタンドからピッチ全体を見渡せる構造になっており、熱い応援と迫力あるプレーを間近で体感できます。",
    highlights: [
      "JR鳥栖駅から徒歩3分の圧倒的なアクセス性",
      "タッチラインまで最短距離で設計された高い臨場感",
      "試合開催日に賑わうスタジアムグルメ（スタグル）広場"
    ],
    hours: "試合・イベント開催時間に準ずる",
    holiday: "イベント開催日以外はスタンド閉鎖",
    price: "観戦チケット料金に準ずる",
    access: "JR鹿児島本線・長崎本線 鳥栖駅から徒歩約3分",
    reserveLabel: "サガン鳥栖 観戦チケットを予約・購入する",
    reserveUrl: "https://www.sagan-tosu.net/ticket/",
    asoboUrl: "https://www.asobo-saga.jp/"
  },
  {
    id: 7,
    name: "御手水の滝（おちょうずのたき）",
    area: "鳥栖市河内町",
    category: "自然・避暑地・キャンプ",
    image: "https://images.unsplash.com/photo-1432405972618-c60b0225b8f9?auto=format&fit=crop&w=1000&q=80",
    summary: "九千部山麓の深い渓谷に落ちる落差約22mの優美な滝。夏は避暑地として賑わい、キャンプ場も隣接しています。",
    description: "鳥栖市北部の九千部山（くせんぶやま）の麓、河内ダムのさらに奥に位置する自然豊かな滝です。昔、この滝の水で手や口を清めて山頂の神社へ参拝したことから「御手水の滝」と名付けられました。夏場には涼を求める多くの観光客が訪れます。",
    highlights: [
      "岩肌を白糸のように滑り落ちる落差約22m・幅約6mの清涼感あふれる滝",
      "滝のすぐそばまで近づける遊歩道とマイナスイオンたっぷりの渓谷美",
      "隣接する「御手水の滝キャンプ場」での川遊びや夏季のそうめん流し"
    ],
    hours: "散策自由（キャンプ場・夏季営業施設は日中の営業時間に準ずる）",
    holiday: "無休（冬季は積雪・路面凍結に注意）",
    price: "無料（夏季駐車場・キャンプ場利用は別途料金）",
    access: "JR鳥栖駅から車で約25分／長崎自動車道 鳥栖ICから車で約25分",
    reserveLabel: "周辺キャンプ場・アウトドア体験を予約する",
    /booking/: "https://www.nap-camp.com/saga/",
    asoboUrl: "https://www.asobo-saga.jp/"
  }
];

/* =========================================
   共通ヘッダー・フッター自動挿入処理
========================================= */
function renderCommonLayout(activePage) {
  const headerEl = document.getElementById("common-header");
  const footerEl = document.getElementById("common-footer");

  if (headerEl) {
    headerEl.innerHTML = `
      <header class="site-header">
        <div class="container header-inner">
          <a href="top-page.html" class="site-logo">
            <span class="logo-badge">佐賀県</span>
            <span>鳥栖市観光案内</span>
          </a>
          <nav class="global-nav" aria-label="メインナビゲーション">
            <a href="top-page.html" class="${activePage === 'top' ? 'active' : ''}">トップページ</a>
            <a href="/#spots-section" class="${activePage === 'detail' ? 'active' : ''}">観光名所</a>
            <a href="/access/" class="${activePage === 'access' ? 'active' : ''}">アクセスマップ</a>
            <a href="/about/" class="${activePage === 'about' ? 'active' : ''}">鳥栖市の概要</a>
          </nav>
        </div>
      </header>
    `;
  }

  if (footerEl) {
    footerEl.innerHTML = `
      <footer class="site-footer">
        <div class="container">
          <div class="footer-inner">
            <div class="footer-brand">
              <h3>佐賀県鳥栖市 公式観光案内ポータル</h3>
              <p>九州のクロスロード・鳥栖市。ショッピング、自然渓谷、歴史ある田代売薬、熱狂のスポーツ観戦まで魅力あふれる旅をご案内します。</p>
            </div>
            <div class="footer-links">
              <a href="top-page.html">トップページ</a>
              <a href="/access/">アクセスマップ</a>
              <a href="/about/">鳥栖市の概要</a>
              <a href="https://www.asobo-saga.jp/" target="_blank" rel="noopener noreferrer">あそぼーさが（佐賀県観光連盟）↗</a>
            </div>
          </div>
          <div class="footer-copy">
            &copy; Tosu City Tourism Portal Front-End Demo. All Rights Reserved.
          </div>
        </div>
      </footer>
    `;
  }
}