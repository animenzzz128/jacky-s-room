// 界面文字（中 / 英）。面板内容在 data/content.json。

const STRINGS = {
  loading: { zh: '正在整理房间…', en: 'Tidying up the room…' },
  loadingTips: {
    zh: ['正在给猫喂食…', '正在泡咖啡…', '正在擦眼镜…', '正在给青蛙拍灰…'],
    en: ['Feeding the cat…', 'Brewing coffee…', 'Cleaning glasses…', 'Dusting the frog…'],
  },
  roomLabel: { zh: '房间里的物件', en: 'Things in the room' },
  panHint: { zh: '← 左右滑动看看 →', en: '← Swipe to look around →' },

  // HUD
  hudSound: { zh: '声音', en: 'Sound' },
  hudSoundOn: { zh: '声音：开', en: 'Sound: on' },
  hudSoundOff: { zh: '声音：关', en: 'Sound: off' },
  hudLang: { zh: 'EN', en: '中' },
  hudLangLabel: { zh: 'Switch to English', en: '切换到中文' },
  hudList: { zh: '清单', en: 'Items' },
  hudQuick: { zh: '快速浏览', en: 'Quick view' },
  hudAlbum: { zh: '相册', en: 'Album' },
  hudContact: { zh: '联系我', en: 'Contact' },

  // 站长模式

  // 物件名称（悬停标签 & 读屏）
  hot_window: { zh: '窗户：我的足迹', en: 'Window: places I\'ve been' },
  hot_lamp: { zh: '台灯：开关灯', en: 'Lamp: lights on / off' },
  hot_books: { zh: '技能书', en: 'Skill books' },
  hot_mug: { zh: '马克杯：冷知识', en: 'Mug: fun facts' },
  hot_laptop: { zh: '笔记本电脑：工作与项目', en: 'Laptop: work & projects' },
  hot_avatar: { zh: '关于我', en: 'About me' },
  hot_headphones: { zh: '耳机：最近在听', en: 'Headphones: now playing' },
  hot_bookshelf: { zh: '书架：书单', en: 'Bookshelf: reading list' },
  hot_frog: { zh: '青蛙玩偶', en: 'Frog plush' },
  hot_cat: { zh: '小猫', en: 'Cat' },
  hot_plant: { zh: '绿萝：正在学习', en: 'Pothos: what I\'m learning' },
  hot_tallshelf: { zh: '高书架：我的经历', en: 'Tall bookshelf: my story' },
  hot_trophy: { zh: '奖杯：荣誉', en: 'Trophy: awards' },
  hot_record: { zh: '唱片机：播放 / 停止音乐', en: 'Record player: play / stop music' },
  hot_sticky: { zh: '便利贴：今年想做的事', en: 'Sticky notes: goals this year' },
  hot_chest: { zh: '收藏箱：全部记忆', en: 'Chest: all memories' },
  hot_clock: { zh: '挂钟：现在几点', en: 'Clock: what time is it' },
  hot_phone: { zh: '手机：联系我', en: 'Phone: contact me' },
  hot_calendar: { zh: '挂历：最近在忙', en: 'Calendar: what I\'m up to' },
  hot_corkboard: { zh: '软木板：照片墙', en: 'Cork board: photo wall' },
  hot_certificate: { zh: '证书：教育', en: 'Certificate: education' },
  hot_poster: { zh: '海报：爱好', en: 'Poster: hobbies' },

  // 通用
  close: { zh: '关闭', en: 'Close' },
  prev: { zh: '← 上一个', en: '← Prev' },
  next: { zh: '下一个 →', en: 'Next →' },
  more: { zh: '了解更多', en: 'Learn more' },
  back: { zh: '← 返回', en: '← Back' },
  copy: { zh: '复制', en: 'Copy' },
  copied: { zh: '已复制！', en: 'Copied!' },
  crispFont: { zh: 'Aa 清晰字体', en: 'Aa Clear font' },
  pixelFont: { zh: 'Aa 像素字体', en: 'Aa Pixel font' },

  // 面板标题
  p_about: { zh: '关于我', en: 'About me' },
  p_os: { zh: 'PixelOS', en: 'PixelOS' },
  p_timeline: { zh: '我的经历', en: 'My story' },
  p_skills: { zh: '技能书', en: 'Skill books' },
  p_music: { zh: '最近在听', en: 'Now playing' },
  p_places: { zh: '我的足迹', en: 'Places' },
  p_facts: { zh: '冷知识', en: 'Fun facts' },
  p_contact: { zh: '联系我', en: 'Contact' },
  p_quick: { zh: '快速浏览', en: 'Quick view' },
  p_list: { zh: '物件清单', en: 'All items' },
  p_album: { zh: '记忆相册', en: 'Memory album' },
  p_reading: { zh: '书单', en: 'Reading list' },
  p_goals: { zh: '今年想做的事', en: 'Goals this year' },
  p_awards: { zh: '荣誉', en: 'Awards' },
  p_education: { zh: '教育', en: 'Education' },
  p_now: { zh: '最近在忙', en: 'Now' },
  p_learning: { zh: '正在学习', en: 'Learning' },
  p_hobbies: { zh: '爱好', en: 'Hobbies' },
  recordOn: { zh: '♪ 放一张唱片', en: '♪ Spinning a record' },
  recordOff: { zh: '唱片停了', en: 'Record stopped' },
  clockYou: { zh: '你那边现在是 {you}', en: 'It\'s {you} where you are' },
  clockBoth: { zh: '你那边现在是 {you}，我这边是 {me}', en: 'It\'s {you} for you and {me} for me' },

  // 关于我
  nowTitle: { zh: '最近', en: 'Lately' },

  // PixelOS
  os_work: { zh: '工作经历.exe', en: 'experience.exe' },
  os_projects: { zh: '项目', en: 'projects' },
  os_resume: { zh: '简历.pdf', en: 'resume.pdf' },
  os_contact: { zh: '联系我.txt', en: 'contact.txt' },
  os_hint: { zh: '点击图标打开', en: 'Click an icon to open it' },
  os_noResume: { zh: '简历还没放上来，在 content.json 的 contact.resume 里填链接。', en: 'No resume yet. Add a link at contact.resume in content.json.' },
  os_myRole: { zh: '我的角色', en: 'My role' },
  os_open: { zh: '打开链接', en: 'Open link' },

  // 经历
  page: { zh: '第 {n} / {total} 页', en: 'Page {n} / {total}' },

  // 冷知识
  anotherFact: { zh: '再来一条', en: 'Another one' },

  // 音乐
  bgmPlay: { zh: '▶ 播放小屋背景音乐', en: '▶ Play room music' },
  bgmStop: { zh: '■ 停止背景音乐', en: '■ Stop room music' },
  bgmNote: { zh: '原型里的音乐是浏览器实时合成的，正式版换成授权的 lo-fi 曲子。', en: 'The prototype synthesizes music live. Swap in a licensed lo-fi track later.' },

  // 足迹
  lived: { zh: '住过', en: 'Lived' },
  visited: { zh: '去过', en: 'Visited' },

  // 彩蛋
  frogSay: { zh: '呱！', en: 'Ribbit!' },
  catSay: { zh: '呼噜噜～', en: 'Purrr~' },
  lampOff: { zh: '关灯了，晚安～', en: 'Lights off. Good night~' },
  lampOn: { zh: '开灯！', en: 'Lights on!' },

  // 记忆
  memory: { zh: '记忆', en: 'Memory' },
  memEmpty: { zh: '还没有照片摆件。', en: 'No photo objects yet.' },
  memInRoom: { zh: '在房间里', en: 'In the room' },
  memInAlbum: { zh: '在相册里', en: 'In the album' },
  memNew: { zh: '新！', en: 'New!' },

  // 快速浏览
  q_intro: { zh: '不想逛房间？这里是全部内容。', en: 'In a hurry? Everything is here.' },
  q_experience: { zh: '经历', en: 'Experience' },
  q_projects: { zh: '项目', en: 'Projects' },
  q_timeline: { zh: '时间线', en: 'Timeline' },
  q_skills: { zh: '技能', en: 'Skills' },
  q_memories: { zh: '记忆', en: 'Memories' },

  // 进屋标题卡
  tc_hint: { zh: '点点房间里的东西，看看我的经历、项目和故事。', en: 'Click things in the room to find my work, projects and stories.' },
  tc_music: { zh: '🎵 带上音乐进屋', en: '🎵 Come in with music' },
  tc_quiet: { zh: '安静地进屋', en: 'Come in quietly' },
  tc_text: { zh: '赶时间？看文字版', en: 'In a hurry? Read the text version' },

  // 探索进度
  hudProgress: { zh: '已探索 {n}/{total}', en: 'Explored {n}/{total}' },
  hudProgressLabel: { zh: '已探索 {n}/{total}。点一下，闪一闪还没打开的物件', en: 'Explored {n}/{total}. Click to flash the objects left' },
  revealLeft: { zh: '还有 {n} 个没打开，正在闪的就是～', en: '{n} left to find: they are the flashing ones~' },
  allFound: { zh: '你把房间里的东西都看遍啦！谢谢你来玩～想聊聊的话随时找我。', en: 'You found everything in the room! Thanks for stopping by. Say hi any time.' },
  guideHint: { zh: '点点房间里的东西 · 左右滑动看看', en: 'Tap things in the room · swipe to look around' },
  guideRotate: { zh: '横过手机，房间会更大', en: 'Turn your phone sideways for a bigger room' },

  // 分享
  share: { zh: '🔗 链接', en: '🔗 Link' },
  shareLabel: { zh: '复制这一页的链接', en: 'Copy a link to this page' },
  shareDone: { zh: '链接已复制，可以发给朋友了', en: 'Link copied' },

  // 关于这个小屋
  p_credits: { zh: '关于这个小屋', en: 'About this room' },
  cr_made_h: { zh: '谁做的', en: 'Who made it' },
  cr_made: { zh: '构思、美术方向和内容：Jacky。设计稿和初版原型由 Claude（Anthropic）在 Jacky 的指导下编写，之后用 Claude Code 继续开发；Google AI Studio 提供了最初的脚手架。', en: 'Concept, art direction and content: Jacky. The design brief and first prototype were written by Claude (Anthropic) under Jacky’s direction and built further with Claude Code; Google AI Studio provided the first scaffold.' },
  cr_art_h: { zh: '美术', en: 'Art' },
  cr_art: { zh: '书桌这一块是 AI 生成的插画，再用脚本吸附成像素网格；房间四周、眨眼、照片摆件是用代码逐像素画的。', en: 'The desk scene is an AI-generated illustration snapped to a pixel grid. The rest of the room, the blinking and the photo objects are drawn pixel by pixel in code.' },
  cr_font_h: { zh: '字体与声音', en: 'Font and sound' },
  cr_font: { zh: '字体是 Fusion Pixel Font 12px（SIL Open Font License 1.1）。背景音乐和音效都在你的浏览器里实时合成。', en: 'The font is Fusion Pixel Font 12px (SIL Open Font License 1.1). Music and sound effects are synthesized live in your browser.' },
  cr_privacy_h: { zh: '隐私', en: 'Privacy' },
  cr_privacy: { zh: '不用 Cookie，不做统计。语言、声音设置和你看过哪些东西只记在你自己的浏览器里。', en: 'No cookies, no analytics. Your language, sound setting and what you have opened are only stored in your own browser.' },
  cr_source: { zh: '源代码', en: 'Source code' },
  cr_fontLink: { zh: '字体项目', en: 'Font project' },
};

let lang = 'zh';

export function initLang() {
  // 优先级：网址里的 ?lang=en / ?lang=zh（分享链接用）→ 上次选的 → 浏览器语言
  const fromUrl = new URLSearchParams(location.search).get('lang');
  const saved = localStorage.getItem('room.lang');
  if (fromUrl === 'zh' || fromUrl === 'en') lang = fromUrl;
  else if (saved === 'zh' || saved === 'en') lang = saved;
  else lang = (navigator.language || 'zh').toLowerCase().startsWith('zh') ? 'zh' : 'en';
  document.documentElement.lang = lang === 'zh' ? 'zh-CN' : 'en';
  return lang;
}

export function getLang() {
  return lang;
}

export function setLang(next) {
  lang = next;
  localStorage.setItem('room.lang', lang);
  document.documentElement.lang = lang === 'zh' ? 'zh-CN' : 'en';
}

/** UI 文字：s('close') / s('page', {n:1,total:3}) */
export function s(key, vars) {
  const entry = STRINGS[key];
  if (!entry) return key;
  let text = entry[lang] ?? entry.zh;
  if (vars && typeof text === 'string') {
    for (const [k, v] of Object.entries(vars)) text = text.replace(`{${k}}`, v);
  }
  return text;
}

/** 内容文字：{zh, en} → 当前语言；字符串原样返回 */
export function t(value) {
  if (value == null) return '';
  if (typeof value === 'string' || Array.isArray(value)) return value;
  return value[lang] ?? value.zh ?? '';
}
