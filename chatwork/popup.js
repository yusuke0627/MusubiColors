// MusubiColors — Melty Pink for Chatwork (popup script)
(() => {
  const STORAGE_KEY = "theme";
  const DEFAULT_THEME = "melty-pink";
  const VALID_THEMES = new Set(["melty-pink", "melty-pink-milk", "off"]);
  const CHATWORK_HOSTS = new Set(["www.chatwork.com", "kcw.kddi.ne.jp"]);

  const radios = Array.from(document.querySelectorAll('input[name="theme"]'));
  const darkGuardBanner = document.getElementById("darkGuardBanner");
  const statusText = document.getElementById("statusText");

  const setSelectedRadio = (value) => {
    const theme = VALID_THEMES.has(value) ? value : DEFAULT_THEME;
    for (const radio of radios) {
      radio.checked = radio.value === theme;
    }
  };

  const updateStatusLabel = (theme, isChatworkTab) => {
    if (!isChatworkTab) {
      statusText.textContent = "Chatwork タブを開くと自動で反映されます";
      return;
    }
    if (theme === "off") {
      statusText.textContent = "デフォルト表示に戻しました";
    } else if (theme === "melty-pink-milk") {
      statusText.textContent = "Melty Pink Milk を適用中です";
    } else {
      statusText.textContent = "Melty Pink を適用中です";
    }
  };

  let activeTabIsChatwork = false;

  // 保存済み設定を読み込み
  chrome.storage.sync.get({ [STORAGE_KEY]: DEFAULT_THEME }, (result) => {
    const theme = VALID_THEMES.has(result[STORAGE_KEY])
      ? result[STORAGE_KEY]
      : DEFAULT_THEME;
    setSelectedRadio(theme);

    // 現在タブが Chatwork かどうか、また Chatwork 側がダークモードか確認
    chrome.tabs.query({ active: true, currentWindow: true }, (tabs) => {
      const tab = tabs?.[0];
      if (!tab?.url || !tab.id) {
        updateStatusLabel(theme, false);
        return;
      }
      try {
        const host = new URL(tab.url).host;
        activeTabIsChatwork = CHATWORK_HOSTS.has(host);
      } catch {
        activeTabIsChatwork = false;
      }

      if (!activeTabIsChatwork) {
        updateStatusLabel(theme, false);
        return;
      }

      chrome.tabs.sendMessage(tab.id, { type: "MUSUBI_GET_STATUS" }, (response) => {
        if (chrome.runtime.lastError || !response) {
          statusText.textContent = "Chatwork タブを再読み込みすると反映されます";
          return;
        }
        const isDark = response.chatworkMode === "dark";
        darkGuardBanner.hidden = !isDark;
        if (isDark) {
          statusText.textContent = "公式ライトモード時に適用されます";
        } else {
          updateStatusLabel(theme, true);
        }
      });
    });
  });

  // テーマ切替時に chrome.storage.sync を更新（全 Chatwork タブへ即時反映）
  for (const radio of radios) {
    radio.addEventListener("change", () => {
      if (!radio.checked) return;
      const nextTheme = radio.value;
      chrome.storage.sync.set({ [STORAGE_KEY]: nextTheme }, () => {
        if (!darkGuardBanner.hidden) return;
        updateStatusLabel(nextTheme, activeTabIsChatwork);
      });
    });
  }
})();
