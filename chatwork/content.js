// MusubiColors — Melty Pink for Chatwork (content script)
// テーマ適用状態の管理・chrome.storage.sync との即時同期・公式ダークモード自動検知を行います。
(() => {
  const STORAGE_KEY = "theme";
  const CACHE_KEY = "musubiColors.chatwork.theme";
  const DEFAULT_THEME = "melty-pink";
  const VALID_THEMES = new Set(["melty-pink", "melty-pink-milk", "off"]);

  const normalizeTheme = (value) =>
    typeof value === "string" && VALID_THEMES.has(value) ? value : DEFAULT_THEME;

  // FOUC（読み込み時の一瞬のちらつき）を防ぐため、localStorage キャッシュで即座に属性を適用
  const applyTheme = (rawTheme) => {
    const theme = normalizeTheme(rawTheme);
    const root = document.documentElement;
    if (theme === "off") {
      delete root.dataset.musubiTheme;
    } else {
      root.dataset.musubiTheme = theme;
    }
    try {
      localStorage.setItem(CACHE_KEY, theme);
    } catch {
      // ストレージ制限環境ではキャッシュをスキップ
    }
    return theme;
  };

  // Chatwork 本体のテーマモード（html.light / html.dark）を判定
  const detectChatworkMode = () => {
    const htmlCls = document.documentElement.classList;
    const bodyCls = document.body?.classList;
    if (htmlCls.contains("dark") || bodyCls?.contains("dark")) {
      return "dark";
    }
    if (htmlCls.contains("light") || bodyCls?.contains("light")) {
      return "light";
    }
    return "unknown";
  };

  let currentTheme = DEFAULT_THEME;
  try {
    currentTheme = applyTheme(localStorage.getItem(CACHE_KEY) || DEFAULT_THEME);
  } catch {
    currentTheme = applyTheme(DEFAULT_THEME);
  }

  // chrome.storage.sync から正式な設定を読み込んで同期
  if (typeof chrome !== "undefined" && chrome.storage?.sync) {
    chrome.storage.sync.get({ [STORAGE_KEY]: DEFAULT_THEME }, (result) => {
      if (chrome.runtime.lastError) return;
      currentTheme = applyTheme(result[STORAGE_KEY]);
    });

    chrome.storage.onChanged.addListener((changes, areaName) => {
      if (areaName !== "sync" || !changes[STORAGE_KEY]) return;
      currentTheme = applyTheme(changes[STORAGE_KEY].newValue);
    });
  }

  // ポップアップからのステータス問い合わせに応答
  if (typeof chrome !== "undefined" && chrome.runtime?.onMessage) {
    chrome.runtime.onMessage.addListener((message, _sender, sendResponse) => {
      if (message?.type === "MUSUBI_GET_STATUS") {
        sendResponse({
          theme: currentTheme,
          chatworkMode: detectChatworkMode(),
        });
      }
    });
  }
})();
