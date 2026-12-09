"""Build static localized Pocket Word pages. Run with: python3 build.py"""
from html import escape
from pathlib import Path
import json

ROOT = Path(__file__).parent
BASE = "https://pocketword.site"
JLPT = "https://apps.apple.com/app/id6768330065"
JLPT_GOOGLE_PLAY = "https://play.google.com/store/apps/details?id=com.jlkim.jlptpocketword"
HSK = "https://apps.apple.com/app/id6761183360"
HSK_GOOGLE_PLAY = "https://play.google.com/store/apps/details?id=com.jlkim.hskpocketword"
LOCALES = {
    "en": {
        "path": "/", "lang": "en", "label": "English",
        "title": "JLPT Pocket Word & HSK Pocket Word | Pocket Word",
        "description": "Explore JLPT Pocket Word for Japanese and HSK Pocket Word for Chinese. Study vocabulary by level with quick quizzes, review, pronunciation, and daily practice.",
        "eyebrow": "JLPT vocabulary app for iPhone and Android",
        "h1": "JLPT Pocket Word: Japanese vocabulary from N5 to N1",
        "lead": "Study Japanese words from JLPT N5 to N1 in 10-question sets. Missed words return for review, with example sentences, reading guides, and pronunciation. Pocket Word also offers HSK vocabulary practice for Chinese learners.",
        "chips": ["Japanese JLPT N5–N1", "Chinese HSK", "Made for everyday study"],
        "primary": "Explore JLPT Pocket Word", "nav_apps": "Apps", "nav_features": "How it works",
        "features_eyebrow": "JLPT Pocket Word", "features_title": "A clearer path through JLPT vocabulary",
        "features_intro": "Start with your JLPT level and use the app's study tools to keep making progress.",
        "features": [
            ("Study by level", "Practice Japanese vocabulary from JLPT N5 through N1 and see your progress for each level."),
            ("Quiz and review", "Finish a focused set of 10 questions. Words you miss come back for review, so you can practice them again."),
            ("Find and hear words", "Search the vocabulary list, view readings and example sentences, save favorites, and play pronunciation."),
        ],
        "gallery_eyebrow": "Inside the app", "gallery_title": "See the study flow",
        "gallery_intro": "Explore review, widgets, word radio, and more in these iPhone previews. Scroll sideways to see every screen.",
        "shots": ["Review missed words", "Home Screen widgets", "Word radio", "JLPT level progress", "Examples and word details", "Study reminders"],
        "hsk_gallery_title": "HSK Pocket Word in action", "hsk_gallery_intro": "Study Chinese vocabulary across HSK levels, search by Hanzi or pinyin, and revisit words with examples and audio.",
        "hsk_shots": ["Vocabulary quiz", "HSK level progress", "Search by Hanzi or pinyin", "Word details", "Daily reminder"],
        "apps_eyebrow": "Our apps", "apps_title": "Choose what you're learning",
        "apps_intro": "Two focused vocabulary apps for Japanese and Chinese learners.",
        "jlpt_name": "JLPT Pocket Word", "jlpt_copy": "Study Japanese words by JLPT level with quizzes, furigana, example sentences, favorites, and review.",
        "hsk_name": "HSK Pocket Word", "hsk_copy": "Practice Chinese vocabulary for the HSK with short quizzes and repeated review.",
        "app_cta": "View on the App Store",
        "faq_eyebrow": "Quick answers", "faq_title": "About Pocket Word",
        "faq": [
            ("What is JLPT Pocket Word?", "JLPT Pocket Word is a vocabulary app for Japanese learners on iPhone and Android. It organizes words by JLPT level from N5 to N1 and offers quizzes, review, pronunciation, and examples."),
            ("How long is a study session?", "Each study set has 10 questions, so you can practice JLPT vocabulary in a short break."),
            ("How can I review words I missed?", "Missed words return automatically for review. You can also review them after a quiz, save favorites, or find words in the vocabulary list."),
            ("Is there an app for Chinese vocabulary?", "Yes. HSK Pocket Word is the companion app for Chinese HSK vocabulary practice."),
        ],
        "contact": "Contact the developer", "privacy_jlpt": "JLPT privacy policy", "privacy_hsk": "HSK privacy policy",
    },
    "ko": {
        "path": "/ko/", "lang": "ko", "label": "한국어",
        "title": "JLPT 포켓 단어: 내 손안의 일본어 단어장 | Pocket Word",
        "description": "JLPT N5부터 N1까지 일본어 단어를 10문제 퀴즈와 오답 복습으로 공부하세요. iPhone·Android에서 예문, 후리가나, 발음 듣기를 지원하는 JLPT 포켓 단어와 HSK 포켓 단어를 소개합니다.",
        "eyebrow": "iPhone·Android용 JLPT 일본어 단어 앱", "h1": "JLPT 포켓 단어: 내 손안의 일본어 단어장",
        "lead": "JLPT N5부터 N1까지 일본어 단어를 10문제씩 공부하세요. 틀린 단어는 다시 출제되며 예문, 한자 읽기, 발음 듣기를 지원합니다. 중국어 학습자를 위한 HSK 포켓 단어도 함께 소개합니다.",
        "chips": ["일본어 JLPT N5–N1", "중국어 HSK", "부담 없는 매일 학습"],
        "primary": "JLPT 앱 살펴보기", "nav_apps": "앱", "nav_features": "학습 방법",
        "features_eyebrow": "JLPT 포켓 단어: 내 손안의 일본어 단어장", "features_title": "JLPT 단어, 단계별로 꾸준히",
        "features_intro": "자신의 JLPT 레벨에서 시작해 학습 현황을 확인하며 필요한 단어에 집중하세요.",
        "features": [
            ("레벨별 단어 학습", "JLPT N5부터 N1까지 레벨별 단어를 공부하고 진행 상황을 확인할 수 있습니다."),
            ("퀴즈와 오답 복습", "10문제씩 집중해서 풀고, 틀린 단어가 다시 나오면 반복해서 익힐 수 있습니다."),
            ("검색과 발음 듣기", "단어장 검색, 읽기와 예문 확인, 즐겨찾기, 발음 듣기로 단어를 익혀 보세요."),
        ],
        "gallery_eyebrow": "앱 미리보기", "gallery_title": "학습 화면 살펴보기",
        "gallery_intro": "오답 복습부터 위젯, 단어 라디오까지 새로워진 iPhone 화면을 살펴보세요. 가로로 넘기면 모든 이미지를 볼 수 있어요.",
        "shots": ["오답 복습", "홈 화면 위젯", "단어 라디오", "JLPT 레벨별 학습", "예문과 단어 상세", "학습 알림"],
        "hsk_gallery_title": "HSK 포켓 단어 미리보기", "hsk_gallery_intro": "HSK 레벨별 중국어 단어를 공부하고, 한자·병음으로 검색하며, 예문과 발음을 확인하세요.",
        "hsk_shots": ["단어 퀴즈", "HSK 레벨별 학습", "한자·병음 검색", "단어 상세", "매일 학습 알림"],
        "apps_eyebrow": "Pocket Word 앱", "apps_title": "배우고 싶은 언어를 고르세요",
        "apps_intro": "일본어와 중국어 어휘 학습에 집중한 두 가지 앱입니다.",
        "jlpt_name": "JLPT 포켓 단어: 내 손안의 일본어 단어장", "jlpt_copy": "JLPT 레벨별 일본어 단어를 퀴즈, 후리가나, 예문, 즐겨찾기, 복습으로 학습하세요.",
        "hsk_name": "HSK 포켓 단어", "hsk_copy": "짧은 퀴즈와 반복 복습으로 HSK 중국어 핵심 단어를 연습하세요.",
        "app_cta": "App Store에서 보기",
        "faq_eyebrow": "자주 묻는 질문", "faq_title": "Pocket Word가 궁금하다면",
        "faq": [
            ("JLPT 포켓 단어: 내 손안의 일본어 단어장은 어떤 앱인가요?", "iPhone과 Android에서 사용할 수 있는 일본어 단어 앱입니다. JLPT N5부터 N1까지 단어를 레벨별로 학습하며 퀴즈, 복습, 발음, 예문 기능을 사용할 수 있습니다."),
            ("한 번에 몇 문제를 공부하나요?", "한 세트는 10문제로 구성되어 있어 짧은 시간에도 JLPT 단어를 공부할 수 있습니다."),
            ("틀린 단어는 어떻게 복습하나요?", "틀린 단어는 다시 출제되어 반복해서 익힐 수 있습니다. 퀴즈 결과에서 복습하거나 즐겨찾기에 저장하고 단어장에서 찾아볼 수도 있습니다."),
            ("일본어 단어 공부를 처음 시작할 때 어떻게 사용하면 좋나요?", "히라가나와 가타카나를 익힌 뒤 JLPT N5 레벨을 선택해 10문제씩 풀어보세요. 답을 고른 뒤 단어의 읽기와 뜻, 예문, 발음을 확인하고 틀린 단어를 다시 복습하세요. 문법과 듣기 공부도 함께 진행하면 좋습니다."),
            ("JLPT 포켓 단어는 어떤 학습자에게 적합한가요?", "JLPT N5부터 N1까지 레벨별 일본어 어휘를 익히려는 분, 출퇴근길에 짧은 퀴즈를 풀고 싶은 분, 틀린 단어와 즐겨찾기 단어를 반복해서 복습하려는 분에게 적합합니다. 회화나 문법 설명이 중심인 강의 앱을 찾는 경우에는 별도의 학습 자료도 함께 활용하세요."),
            ("외운 일본어 단어를 자꾸 잊어버리면 어떻게 복습하나요?", "틀린 단어가 다시 나오면 읽기와 뜻을 떠올린 뒤 답을 고르세요. 답변 후 예문과 발음을 확인하고, 계속 헷갈리는 단어는 즐겨찾기에 저장해 모아서 학습할 수 있습니다. 한 번에 많은 문제를 풀기보다 짧게 나누어 꾸준히 복습해 보세요."),
            ("무료로 사용할 수 있나요? 가격은 어디서 확인하나요?", "다운로드 가격과 앱 내 구매 여부는 App Store 또는 Google Play의 최신 상품 정보를 확인하세요. 설치한 앱의 이용권 안내에서 현재 이용 가능한 기능과 구매 옵션을 확인할 수 있습니다. iOS와 Android의 판매 조건은 다를 수 있으며, 가격은 각 스토어의 국가·통화에 따라 표시됩니다."),
            ("중국어 단어 앱도 있나요?", "네. HSK 포켓 단어로 중국어 HSK 어휘를 공부할 수 있습니다."),
        ],
        "contact": "개발자에게 문의", "privacy_jlpt": "JLPT 개인정보 처리방침", "privacy_hsk": "HSK 개인정보 처리방침",
    },
    "zh-CN": {
        "path": "/zh-cn/", "lang": "zh-CN", "label": "简体中文",
        "title": "JLPT口袋单词：掌上日语单词本 | Pocket Word",
        "description": "了解 JLPT口袋单词：掌上日语单词本和 HSK Pocket Word。按级别学习日语与汉语词汇，练习测验、错题复习和发音。",
        "eyebrow": "iPhone 和 Android 日语 JLPT 词汇应用", "h1": "JLPT口袋单词：掌上日语单词本",
        "lead": "按 JLPT N5 至 N1 级别学习日语词汇，每组完成 10 道题。答错的单词会再次出现，还可查看例句、假名读音并听发音。页面也介绍 HSK Pocket Word。",
        "chips": ["日语 JLPT N5–N1", "汉语 HSK", "适合日常练习"],
        "primary": "了解 JLPT 应用", "nav_apps": "应用", "nav_features": "学习方式",
        "features_eyebrow": "JLPT口袋单词：掌上日语单词本", "features_title": "按级别学习 JLPT 词汇",
        "features_intro": "从适合自己的 JLPT 级别开始，查看进度，有重点地持续练习。",
        "features": [
            ("分级学习", "按 JLPT N5 到 N1 的级别学习日语词汇，并查看各级别的学习进度。"),
            ("测验与错题复习", "每组完成 10 道题；答错的单词会再次出现，帮助你反复巩固。"),
            ("查词与听发音", "搜索词汇、查看读音和例句、收藏单词，并播放发音。"),
        ],
        "gallery_eyebrow": "应用预览", "gallery_title": "看看学习过程",
        "gallery_intro": "通过 iPhone 预览图了解错词复习、小组件、单词电台等功能。横向滚动即可查看全部图片。",
        "shots": ["错词复习", "主屏幕小组件", "单词电台", "JLPT 级别进度", "例句与单词详情", "学习提醒"],
        "hsk_gallery_title": "HSK Pocket Word 应用预览", "hsk_gallery_intro": "按 HSK 级别学习汉语词汇，按汉字或拼音搜索，并通过例句和发音复习。预览图为英文界面。",
        "hsk_shots": ["词汇测验", "HSK 级别进度", "汉字或拼音搜索", "单词详情", "每日提醒"],
        "apps_eyebrow": "Pocket Word 应用", "apps_title": "选择你要学习的语言",
        "apps_intro": "两款专注于日语和汉语词汇的学习应用。",
        "jlpt_name": "JLPT口袋单词：掌上日语单词本", "jlpt_copy": "按 JLPT 级别学习日语词汇，使用测验、假名标注、例句、收藏与复习功能。",
        "hsk_name": "HSK Pocket Word", "hsk_copy": "通过简短测验和反复复习练习 HSK 汉语词汇。",
        "app_cta": "在 App Store 查看",
        "faq_eyebrow": "常见问题", "faq_title": "了解 Pocket Word",
        "faq": [
            ("JLPT口袋单词：掌上日语单词本是什么？", "这是一款面向日语学习者的 iPhone 和 Android 词汇应用，按 JLPT N5 至 N1 分级，提供测验、复习、发音和例句。"),
            ("每组测验有多少题？", "每组包含 10 道题，方便利用短暂休息时间练习 JLPT 词汇。"),
            ("怎样复习答错的单词？", "答错的单词会再次出现，供你反复练习。也可以在测验结果中复习、收藏单词，或在词汇列表中查找。"),
            ("有学习汉语词汇的应用吗？", "有。HSK Pocket Word 可用于练习 HSK 汉语词汇。"),
        ],
        "contact": "联系开发者", "privacy_jlpt": "JLPT 隐私政策", "privacy_hsk": "HSK 隐私政策",
    },
    "zh-TW": {
        "path": "/zh-tw/", "lang": "zh-TW", "label": "繁體中文",
        "title": "JLPT 口袋單字：日文學習與日檢 | Pocket Word",
        "description": "認識 JLPT 口袋單字：日文學習與日檢，以及 HSK Pocket Word。按級別學習日文與中文單字，使用測驗、錯題複習和發音功能。",
        "eyebrow": "iPhone 與 Android 日文 JLPT 單字應用程式", "h1": "JLPT 口袋單字：日文學習與日檢",
        "lead": "按 JLPT N5 至 N1 級別學習日文單字，每組練習 10 題。答錯的單字會再次出現，還可查看例句、假名讀音並聆聽發音。頁面也介紹 HSK Pocket Word。",
        "chips": ["日文 JLPT N5–N1", "中文 HSK", "適合日常練習"],
        "primary": "了解 JLPT 應用程式", "nav_apps": "應用程式", "nav_features": "學習方式",
        "features_eyebrow": "JLPT 口袋單字：日文學習與日檢", "features_title": "按級別學習 JLPT 單字",
        "features_intro": "從適合自己的 JLPT 級別開始，查看進度，有重點地持續練習。",
        "features": [
            ("分級學習", "按 JLPT N5 到 N1 的級別學習日文單字，並查看各級別的學習進度。"),
            ("測驗與錯題複習", "每組練習 10 題；答錯的單字會再次出現，幫助你反覆鞏固。"),
            ("查字與聽發音", "搜尋單字、查看讀音與例句、加入最愛，並播放發音。"),
        ],
        "gallery_eyebrow": "應用程式預覽", "gallery_title": "看看學習流程",
        "gallery_intro": "透過 iPhone 預覽圖了解錯題複習、小工具、單字電台等功能。橫向捲動即可查看所有圖片。",
        "shots": ["錯題複習", "主畫面小工具", "單字電台", "JLPT 級別進度", "例句與單字詳情", "學習提醒"],
        "hsk_gallery_title": "HSK Pocket Word 應用程式預覽", "hsk_gallery_intro": "按 HSK 級別學習中文單字，以漢字或拼音搜尋，並透過例句與發音複習。預覽圖為英文介面。",
        "hsk_shots": ["單字測驗", "HSK 級別進度", "漢字或拼音搜尋", "單字詳情", "每日提醒"],
        "apps_eyebrow": "Pocket Word 應用程式", "apps_title": "選擇你想學的語言",
        "apps_intro": "兩款專注於日文與中文單字的學習應用程式。",
        "jlpt_name": "JLPT 口袋單字：日文學習與日檢", "jlpt_copy": "按 JLPT 級別學習日文單字，使用測驗、假名標註、例句、收藏與複習功能。",
        "hsk_name": "HSK Pocket Word", "hsk_copy": "透過簡短測驗和反覆複習練習 HSK 中文單字。",
        "app_cta": "在 App Store 查看",
        "faq_eyebrow": "常見問題", "faq_title": "認識 Pocket Word",
        "faq": [
            ("JLPT 口袋單字：日文學習與日檢是什麼？", "這是一款供日文學習者使用的 iPhone 與 Android 單字應用程式，按 JLPT N5 至 N1 分級，提供測驗、複習、發音與例句。"),
            ("每組測驗有幾題？", "每組包含 10 題，方便利用短暫休息時間練習 JLPT 單字。"),
            ("如何複習答錯的單字？", "答錯的單字會再次出現，供你反覆練習。也可以在測驗結果中複習、收藏單字，或在單字列表中搜尋。"),
            ("有學習中文單字的應用程式嗎？", "有。HSK Pocket Word 可用來練習 HSK 中文單字。"),
        ],
        "contact": "聯絡開發者", "privacy_jlpt": "JLPT 隱私權政策", "privacy_hsk": "HSK 隱私權政策",
    },
    "vi": {
        "path": "/vi/", "lang": "vi", "label": "Tiếng Việt",
        "title": "JLPT Pocket Word: Tiếng Nhật | Pocket Word",
        "description": "Khám phá JLPT Pocket Word: Tiếng Nhật và HSK Pocket Word. Học từ vựng tiếng Nhật, tiếng Trung theo cấp độ với bài kiểm tra ngắn, ôn tập và phát âm.",
        "eyebrow": "Ứng dụng từ vựng JLPT cho iPhone và Android", "h1": "JLPT Pocket Word: Tiếng Nhật từ N5 đến N1",
        "lead": "Học từ vựng tiếng Nhật từ JLPT N5 đến N1 theo từng bộ 10 câu hỏi. Từ trả lời sai sẽ xuất hiện lại để ôn tập; ứng dụng có câu ví dụ, cách đọc và phát âm. Trang này cũng giới thiệu HSK Pocket Word.",
        "chips": ["Tiếng Nhật JLPT N5–N1", "Tiếng Trung HSK", "Luyện tập mỗi ngày"],
        "primary": "Khám phá ứng dụng JLPT", "nav_apps": "Ứng dụng", "nav_features": "Cách học",
        "features_eyebrow": "JLPT Pocket Word: Tiếng Nhật", "features_title": "Học từ vựng JLPT theo từng cấp độ",
        "features_intro": "Bắt đầu từ cấp độ JLPT phù hợp và theo dõi tiến độ để tập trung vào những từ cần học.",
        "features": [
            ("Học theo cấp độ", "Luyện từ vựng tiếng Nhật từ JLPT N5 đến N1 và theo dõi tiến độ ở từng cấp độ."),
            ("Làm bài và ôn từ sai", "Luyện theo từng bộ 10 câu hỏi. Từ trả lời sai sẽ xuất hiện lại để bạn luyện tập thêm."),
            ("Tra từ và nghe phát âm", "Tìm từ, xem cách đọc và câu ví dụ, lưu từ yêu thích và nghe phát âm."),
        ],
        "gallery_eyebrow": "Xem trước ứng dụng", "gallery_title": "Khám phá quá trình học",
        "gallery_intro": "Khám phá tính năng ôn từ sai, tiện ích, radio từ vựng và nhiều hơn nữa qua ảnh xem trước trên iPhone. Cuộn ngang để xem tất cả hình ảnh.",
        "shots": ["Ôn từ trả lời sai", "Tiện ích Màn hình chính", "Radio từ vựng", "Tiến độ theo cấp độ JLPT", "Ví dụ và chi tiết từ", "Nhắc học hằng ngày"],
        "hsk_gallery_title": "Khám phá HSK Pocket Word", "hsk_gallery_intro": "Học theo cấp độ HSK, tìm từ bằng chữ Hán hoặc pinyin, ôn tập với câu ví dụ và phát âm. Ảnh xem trước dùng giao diện tiếng Anh.",
        "hsk_shots": ["Bài kiểm tra từ vựng", "Tiến độ theo cấp HSK", "Tìm bằng chữ Hán hoặc pinyin", "Chi tiết từ", "Nhắc học hằng ngày"],
        "apps_eyebrow": "Ứng dụng Pocket Word", "apps_title": "Chọn ngôn ngữ bạn muốn học",
        "apps_intro": "Hai ứng dụng tập trung vào từ vựng tiếng Nhật và tiếng Trung.",
        "jlpt_name": "JLPT Pocket Word: Tiếng Nhật", "jlpt_copy": "Học từ vựng tiếng Nhật theo cấp độ JLPT qua bài kiểm tra, cách đọc furigana, câu ví dụ, từ yêu thích và ôn tập.",
        "hsk_name": "HSK Pocket Word", "hsk_copy": "Luyện từ vựng tiếng Trung HSK qua các bài kiểm tra ngắn và ôn tập lặp lại.",
        "app_cta": "Xem trên App Store",
        "faq_eyebrow": "Giải đáp nhanh", "faq_title": "Về Pocket Word",
        "faq": [
            ("JLPT Pocket Word: Tiếng Nhật là gì?", "Đây là ứng dụng từ vựng trên iPhone và Android dành cho người học tiếng Nhật. Từ được chia theo cấp độ JLPT N5 đến N1, kèm bài kiểm tra, ôn tập, phát âm và câu ví dụ."),
            ("Mỗi lần học có bao nhiêu câu hỏi?", "Mỗi bộ học gồm 10 câu hỏi, phù hợp để luyện từ vựng JLPT trong một khoảng nghỉ ngắn."),
            ("Làm sao để ôn những từ trả lời sai?", "Từ trả lời sai sẽ xuất hiện lại để bạn luyện tập. Bạn cũng có thể ôn ở màn hình kết quả, lưu từ yêu thích hoặc tìm trong danh sách từ vựng."),
            ("Có ứng dụng học từ vựng tiếng Trung không?", "Có. HSK Pocket Word giúp bạn luyện từ vựng tiếng Trung theo HSK."),
        ],
        "contact": "Liên hệ nhà phát triển", "privacy_jlpt": "Chính sách quyền riêng tư JLPT", "privacy_hsk": "Chính sách quyền riêng tư HSK",
    },
}

# Localized content already present on the public site.
PAGE_DETAILS = {'en': {'download': 'Download',
        'download_title': 'Download Pocket Word',
        'download_intro': 'Get the app for your device and start studying today.',
        'download_jlpt': 'JLPT Pocket Word',
        'download_hsk': 'HSK Pocket Word',
        'download_japanese': 'Japanese · JLPT N5–N1',
        'download_chinese': 'Chinese · HSK',
        'download_apple': 'Download on the App Store',
        'download_google': 'Get it on Google Play',
        'nav_company': 'Company',
        'company_eyebrow': 'Company',
        'company_title': 'About Pocketword',
        'company_intro': 'Pocketword builds focused vocabulary apps that help learners prepare for language '
                         'proficiency exams, starting with JLPT Pocket Word for Japanese and HSK Pocket Word '
                         'for Chinese.',
        'company_name_label': 'Company',
        'company_ceo_label': 'CEO',
        'company_contact_label': 'Contact',
        'company_faq': '<details><summary>Who makes Pocket Word?</summary><p>Pocket Word apps are built and '
                       'operated by Pocketword, a language-learning app company. For support or business '
                       'inquiries, email <a '
                       'href="mailto:pocketword.cs@pocketword.site">pocketword.cs@pocketword.site</a>.</p></details>',
        'footer_ceo': 'CEO',
        'contact': 'Contact us'},
 'ko': {'download': '다운로드',
        'download_title': 'Pocket Word 다운로드',
        'download_intro': '기기에 맞는 앱을 내려받고 오늘부터 공부를 시작하세요.',
        'download_jlpt': 'JLPT 포켓 단어',
        'download_hsk': 'HSK 포켓 단어',
        'download_japanese': '일본어 · JLPT N5–N1',
        'download_chinese': '중국어 · HSK',
        'download_apple': 'App Store에서 다운로드',
        'download_google': 'Google Play에서 받기',
        'nav_company': '회사 소개',
        'company_eyebrow': '회사 소개',
        'company_title': 'Pocketword 소개',
        'company_intro': 'Pocketword는 어학 시험을 준비하는 학습자를 위한 단어 앱을 만듭니다. 일본어 JLPT 포켓 단어와 중국어 HSK 포켓 단어를 서비스하고 '
                         '있습니다.',
        'company_name_label': '상호',
        'company_ceo_label': '대표',
        'company_contact_label': '문의',
        'company_faq': '<details><summary>Pocket Word는 누가 만드나요?</summary><p>Pocket Word 앱은 언어 학습 앱 회사 '
                       'Pocketword가 개발·운영합니다. 고객 지원 및 비즈니스 문의는 <a '
                       'href="mailto:pocketword.cs@pocketword.site">pocketword.cs@pocketword.site</a>로 '
                       '보내주세요.</p></details>',
        'footer_ceo': '대표',
        'contact': '문의하기'},
 'zh-CN': {'download': '下载',
           'download_title': '下载 Pocket Word',
           'download_intro': '选择适合你设备的应用，今天就开始学习。',
           'download_jlpt': 'JLPT口袋单词',
           'download_hsk': 'HSK Pocket Word',
           'download_japanese': '日语 · JLPT N5–N1',
           'download_chinese': '汉语 · HSK',
           'download_apple': '在 App Store 下载',
           'download_google': '在 Google Play 获取',
           'nav_company': '公司',
           'company_eyebrow': '公司介绍',
           'company_title': '关于 Pocketword',
           'company_intro': 'Pocketword 致力于开发帮助学习者备考语言能力考试的词汇应用，目前提供日语 JLPT口袋单词和汉语 HSK Pocket Word。',
           'company_name_label': '公司名称',
           'company_ceo_label': '负责人',
           'company_contact_label': '联系方式',
           'company_faq': '<details><summary>Pocket Word 由谁开发？</summary><p>Pocket Word 系列应用由语言学习应用公司 '
                          'Pocketword 开发和运营。如需支持或商务合作，请发送邮件至 <a '
                          'href="mailto:pocketword.cs@pocketword.site">pocketword.cs@pocketword.site</a>。</p></details>',
           'footer_ceo': '负责人',
           'contact': '联系我们'},
 'zh-TW': {'download': '下載',
           'download_title': '下載 Pocket Word',
           'download_intro': '選擇適合你裝置的應用程式，今天就開始學習。',
           'download_jlpt': 'JLPT 口袋單字',
           'download_hsk': 'HSK Pocket Word',
           'download_japanese': '日文 · JLPT N5–N1',
           'download_chinese': '中文 · HSK',
           'download_apple': '在 App Store 下載',
           'download_google': '在 Google Play 取得',
           'nav_company': '公司',
           'company_eyebrow': '公司介紹',
           'company_title': '關於 Pocketword',
           'company_intro': 'Pocketword 致力於開發協助學習者準備語言能力檢定的單字應用程式，目前提供日文 JLPT 口袋單字與中文 HSK Pocket Word。',
           'company_name_label': '公司名稱',
           'company_ceo_label': '負責人',
           'company_contact_label': '聯絡方式',
           'company_faq': '<details><summary>Pocket Word 由誰開發？</summary><p>Pocket Word 系列應用程式由語言學習應用程式公司 '
                          'Pocketword 開發與營運。如需支援或商務合作，請寄信至 <a '
                          'href="mailto:pocketword.cs@pocketword.site">pocketword.cs@pocketword.site</a>。</p></details>',
           'footer_ceo': '負責人',
           'contact': '聯絡我們'},
 'vi': {'download': 'Tải xuống',
        'download_title': 'Tải Pocket Word',
        'download_intro': 'Tải ứng dụng cho thiết bị của bạn và bắt đầu học ngay hôm nay.',
        'download_jlpt': 'JLPT Pocket Word',
        'download_hsk': 'HSK Pocket Word',
        'download_japanese': 'Tiếng Nhật · JLPT N5–N1',
        'download_chinese': 'Tiếng Trung · HSK',
        'download_apple': 'Tải trên App Store',
        'download_google': 'Tải trên Google Play',
        'nav_company': 'Công ty',
        'company_eyebrow': 'Công ty',
        'company_title': 'Về Pocketword',
        'company_intro': 'Pocketword phát triển các ứng dụng từ vựng giúp người học chuẩn bị cho các kỳ thi '
                         'năng lực ngôn ngữ, gồm JLPT Pocket Word cho tiếng Nhật và HSK Pocket Word cho '
                         'tiếng Trung.',
        'company_name_label': 'Tên công ty',
        'company_ceo_label': 'Người đại diện',
        'company_contact_label': 'Liên hệ',
        'company_faq': '<details><summary>Ai phát triển Pocket Word?</summary><p>Các ứng dụng Pocket Word '
                       'được phát triển và vận hành bởi Pocketword, công ty chuyên về ứng dụng học ngôn ngữ. '
                       'Để được hỗ trợ hoặc liên hệ hợp tác, vui lòng gửi email đến <a '
                       'href="mailto:pocketword.cs@pocketword.site">pocketword.cs@pocketword.site</a>.</p></details>',
        'footer_ceo': 'Người đại diện',
        'contact': 'Liên hệ'}}
for code, details in PAGE_DETAILS.items():
    LOCALES[code].update(details)

IMAGE_LOCALES = {"en": "en", "ko": "kr", "zh-CN": "cn", "zh-TW": "tw", "vi": "vi"}
JLPT_SCREENSHOTS = ("review", "widgets", "radio", "levels", "details", "reminders")
HSK_IMAGE_LOCALES = {"en": "en", "ko": "kr", "zh-CN": "en", "zh-TW": "en", "vi": "en"}


def e(value):
    return escape(str(value), quote=True)


def url(locale):
    return BASE + LOCALES[locale]["path"]


def page(locale, d):
    image_locale = IMAGE_LOCALES[locale]
    hsk_image_locale = HSK_IMAGE_LOCALES[locale]
    jlpt_policy_anchor = {"en": "en", "ko": "ko", "zh-CN": "zh-cn", "zh-TW": "zh-tw", "vi": "vi"}[locale]
    hsk_policy_anchor = {"en": "en", "ko": "ko", "zh-CN": "en", "zh-TW": "en", "vi": "vi"}[locale]
    hsk_policy_label = d["privacy_hsk"] + (" (English)" if locale in ("zh-CN", "zh-TW") else "")
    canonical = url(locale)
    image = f"{BASE}/images/iphone/{image_locale}/review.webp"
    alternates = "\n".join(
        f'<link rel="alternate" hreflang="{e(code)}" href="{url(code)}">'
        for code in LOCALES
    ) + f'\n<link rel="alternate" hreflang="x-default" href="{BASE}/">'
    language_links = "".join(
        f'<a href="{LOCALES[code]["path"]}" hreflang="{e(code)}" lang="{e(code)}"'
        + (' aria-current="page"' if code == locale else '')
        + f'>{e(item["label"])}</a>'
        for code, item in LOCALES.items()
    )
    chips = "".join(f"<span>{e(item)}</span>" for item in d["chips"])
    features = "".join(
        f'<article class="feature"><div class="number">0{i}</div><h3>{e(title)}</h3><p>{e(body)}</p></article>'
        for i, (title, body) in enumerate(d["features"], 1)
    )
    shots = "".join(
        f'<figure class="shot"><img src="/images/iphone/{image_locale}/{name}.webp" width="900" height="1951" loading="lazy" decoding="async" alt="{e(d["jlpt_name"] + " — " + caption)}"><figcaption>{e(caption)}</figcaption></figure>'
        for name, caption in zip(JLPT_SCREENSHOTS, d["shots"])
    )
    hsk_shots = "".join(
        f'<figure class="shot"><img src="/images/hsk/{hsk_image_locale}/{i}.webp" width="1183" height="2441" loading="lazy" decoding="async" alt="{e("HSK Pocket Word — " + caption)}"><figcaption>{e(caption)}</figcaption></figure>'
        for i, caption in enumerate(d["hsk_shots"], 1)
    )
    faq = "".join(
        f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>'
        for q, a in d["faq"]
    ) + d["company_faq"]
    graph = {
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "Organization", "@id": BASE + "/#organization", "name": "Pocketword", "legalName": "Pocketword", "brand": "Pocket Word", "url": BASE + "/", "logo": BASE + "/jlpt-pocket-word.png", "email": "pocketword.cs@pocketword.site", "contactPoint": {"@type": "ContactPoint", "contactType": "customer support", "email": "pocketword.cs@pocketword.site"}, "founder": {"@type": "Person", "name": "Jaelyung Kim"}},
            {"@type": "WebPage", "@id": canonical + "#webpage", "url": canonical, "name": d["title"], "description": d["description"], "inLanguage": d["lang"], "isPartOf": {"@id": BASE + "/#website"}, "about": [{"@id": BASE + "/#jlpt"}, {"@id": BASE + "/#hsk"}]},
            {"@type": "WebSite", "@id": BASE + "/#website", "name": "Pocket Word", "url": BASE + "/", "publisher": {"@id": BASE + "/#organization"}, "inLanguage": list(LOCALES)},
            {"@type": "SoftwareApplication", "@id": BASE + "/#jlpt", "name": d["jlpt_name"], "alternateName": "JLPT Pocket Word", "applicationCategory": "EducationalApplication", "operatingSystem": "iOS, Android", "url": JLPT, "downloadUrl": [JLPT, JLPT_GOOGLE_PLAY], "image": BASE + "/jlpt-pocket-word.png", "screenshot": [f"{BASE}/images/iphone/{image_locale}/{name}.webp" for name in JLPT_SCREENSHOTS], "description": d["jlpt_copy"], "publisher": {"@id": BASE + "/#organization"}},
            {"@type": "SoftwareApplication", "@id": BASE + "/#hsk", "name": "HSK Pocket Word", "applicationCategory": "EducationalApplication", "operatingSystem": "iOS, Android", "url": HSK, "downloadUrl": [HSK, HSK_GOOGLE_PLAY], "image": BASE + "/hsk-pocket-word.png", "screenshot": [f"{BASE}/images/hsk/{hsk_image_locale}/{i}.webp" for i in range(1, 6)], "description": d["hsk_copy"], "publisher": {"@id": BASE + "/#organization"}},
        ],
    }
    ld = json.dumps(graph, ensure_ascii=False).replace("<", "\\u003c")
    return f"""<!DOCTYPE html>
<html lang="{e(d['lang'])}">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{e(d['title'])}</title>
  <meta name="description" content="{e(d['description'])}">
  <meta name="robots" content="index,follow,max-image-preview:large">
  <meta name="google-site-verification" content="16IrVjWZvAI2gsgWfEkJJM5fsrkRQNJg6jO9v7mw_cU">
  <link rel="canonical" href="{canonical}">
  {alternates}
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Pocket Word">
  <meta property="og:locale" content="{e(d['lang'].replace('-', '_'))}">
  <meta property="og:title" content="{e(d['title'])}">
  <meta property="og:description" content="{e(d['description'])}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:image" content="{image}">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="/jlpt-pocket-word.png">
  <link rel="stylesheet" href="/style.css?v=20261209-iphone">
  <script type="application/ld+json">{ld}</script>
<style>
.download-section{{padding:72px 0;background:#111;color:#fff}}
.download-section .section-head p,.download-section .eyebrow{{color:#bdbdbd}}
.download-section h2{{color:#fff}}
.download-grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:20px;margin-top:28px}}
.download-card{{background:#1c1c1c;border:1px solid #2c2c2c;border-radius:20px;padding:24px}}
.download-card-head{{display:flex;align-items:center;gap:14px;margin-bottom:18px}}
.download-card-head img{{width:60px;height:60px;border-radius:14px}}
.download-card-head h3{{margin:0;font-size:20px;color:#fff}}
.download-card-head p{{margin:2px 0 0;color:#a3a3a3;font-size:14px}}
.store-buttons{{display:flex;flex-direction:column;gap:10px}}
.store-btn{{display:flex;align-items:center;justify-content:center;gap:10px;min-height:56px;padding:12px 20px;border-radius:14px;background:#fff;color:#111;font-size:17px;font-weight:700;text-decoration:none}}
.store-btn:hover,.store-btn:focus-visible{{background:#e8e8e8}}
.store-btn svg{{width:22px;height:22px;flex:none}}
.store-btn.disabled{{background:transparent;color:#8a8a8a;border:1px dashed #444;cursor:default}}
@media (max-width:520px){{.download-section{{padding:48px 0}}}}
</style>
</head>
<body>
  <header class="site-header"><div class="wrap header-inner">
    <a class="brand" href="/"><span class="brand-mark" aria-hidden="true">P</span>Pocket Word</a>
    <div class="header-actions"><a href="#download">{e(d['download'])}</a><a href="#features">{e(d['nav_features'])}</a><a href="#apps">{e(d['nav_apps'])}</a><a href="#company">{e(d['nav_company'])}</a>
      <nav class="language-nav" aria-label="Language">{language_links}</nav>
    </div>
  </div></header>
  <main>
    <div class="hero"><div class="wrap hero-grid">
      <div><div class="eyebrow">{e(d['eyebrow'])}</div><h1>{e(d['h1'])}</h1><p class="lead">{e(d['lead'])}</p>
        <div class="hero-points">{chips}</div><div class="hero-actions"><a class="button" href="#download">{e(d['download'])} <span aria-hidden="true">↓</span></a><a class="button secondary" href="{JLPT}" target="_blank" rel="noopener noreferrer">{e(d['app_cta'])} <span aria-hidden="true">↗</span></a></div>
      </div>
      <div class="hero-art" aria-hidden="true"><img src="/images/iphone/{image_locale}/review.webp" width="900" height="1951" alt="" fetchpriority="high"><img src="/images/iphone/{image_locale}/widgets.webp" width="900" height="1951" alt="" decoding="async"></div>
    </div></div>
    <section class="download-section" id="download"><div class="wrap"><div class="section-head"><div class="eyebrow">{e(d['download'])}</div><h2>{e(d['download_title'])}</h2><p>{e(d['download_intro'])}</p></div><div class="download-grid"><article class="download-card"><div class="download-card-head"><img src="/jlpt-pocket-word.png" width="60" height="60" alt=""><div><h3>{e(d['download_jlpt'])}</h3><p>{e(d['download_japanese'])}</p></div></div><div class="store-buttons"><a class="store-btn" href="{JLPT}" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M16.4 12.6c0-2.6 2.1-3.8 2.2-3.9-1.2-1.8-3.1-2-3.7-2-1.6-.2-3.1.9-3.9.9s-2-.9-3.4-.9C5.9 6.8 4.2 7.8 3.3 9.4c-1.9 3.2-.5 8 1.3 10.6.9 1.3 2 2.7 3.4 2.6 1.3-.1 1.9-.9 3.5-.9s2.1.9 3.5.8c1.4 0 2.4-1.3 3.3-2.6 1-1.5 1.4-2.9 1.5-3-.1 0-2.9-1.1-2.9-4.3zM13.9 4.9c.7-.9 1.2-2.1 1.1-3.3-1 0-2.3.7-3 1.6-.7.8-1.2 2-1.1 3.2 1.1.1 2.3-.6 3-1.5z"/></svg><span>{e(d['download_apple'])}</span></a><a class="store-btn" href="{JLPT_GOOGLE_PLAY}" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M3.6 1.8c-.3.3-.4.7-.4 1.2v18c0 .5.1.9.4 1.2L13.7 12 3.6 1.8zm11.2 11.3 2.6 2.6-11.6 6.6 9-9.2zm3.9-3.9 3 1.7c.9.5.9 1.8 0 2.3l-3 1.7-2.8-2.9 2.8-2.8zM5.8 1.7l11.6 6.6-2.6 2.6-9-9.2z"/></svg><span>{e(d['download_google'])}</span></a></div></article><article class="download-card"><div class="download-card-head"><img src="/hsk-pocket-word.png" width="60" height="60" alt=""><div><h3>{e(d['download_hsk'])}</h3><p>{e(d['download_chinese'])}</p></div></div><div class="store-buttons"><a class="store-btn" href="{HSK}" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M16.4 12.6c0-2.6 2.1-3.8 2.2-3.9-1.2-1.8-3.1-2-3.7-2-1.6-.2-3.1.9-3.9.9s-2-.9-3.4-.9C5.9 6.8 4.2 7.8 3.3 9.4c-1.9 3.2-.5 8 1.3 10.6.9 1.3 2 2.7 3.4 2.6 1.3-.1 1.9-.9 3.5-.9s2.1.9 3.5.8c1.4 0 2.4-1.3 3.3-2.6 1-1.5 1.4-2.9 1.5-3-.1 0-2.9-1.1-2.9-4.3zM13.9 4.9c.7-.9 1.2-2.1 1.1-3.3-1 0-2.3.7-3 1.6-.7.8-1.2 2-1.1 3.2 1.1.1 2.3-.6 3-1.5z"/></svg><span>{e(d['download_apple'])}</span></a><a class="store-btn" href="{HSK_GOOGLE_PLAY}" target="_blank" rel="noopener noreferrer"><svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M3.6 1.8c-.3.3-.4.7-.4 1.2v18c0 .5.1.9.4 1.2L13.7 12 3.6 1.8zm11.2 11.3 2.6 2.6-11.6 6.6 9-9.2zm3.9-3.9 3 1.7c.9.5.9 1.8 0 2.3l-3 1.7-2.8-2.9 2.8-2.8zM5.8 1.7l11.6 6.6-2.6 2.6-9-9.2z"/></svg><span>{e(d['download_google'])}</span></a></div></article></div></div></section>
    <section id="features"><div class="wrap">
      <div class="section-head"><div class="eyebrow">{e(d['features_eyebrow'])}</div><h2>{e(d['features_title'])}</h2><p>{e(d['features_intro'])}</p></div>
      <div class="feature-grid">{features}</div>
    </div></section>
    <section class="gallery-section" id="preview"><div class="wrap">
      <div class="section-head"><div class="eyebrow">{e(d['gallery_eyebrow'])}</div><h2 id="preview-title">{e(d['gallery_title'])}</h2><p>{e(d['gallery_intro'])}</p></div>
      <div class="gallery gallery-jlpt" role="region" aria-labelledby="preview-title" tabindex="0">{shots}</div>
    </div></section>
    <section class="gallery-section" id="hsk-preview"><div class="wrap">
      <div class="section-head"><div class="eyebrow">HSK Pocket Word</div><h2>{e(d['hsk_gallery_title'])}</h2><p>{e(d['hsk_gallery_intro'])}</p></div>
      <div class="gallery gallery-five">{hsk_shots}</div>
    </div></section>
    <section id="apps"><div class="wrap">
      <div class="section-head"><div class="eyebrow">{e(d['apps_eyebrow'])}</div><h2>{e(d['apps_title'])}</h2><p>{e(d['apps_intro'])}</p></div>
      <div class="app-grid">
        <article class="app-card"><div class="app-card-head"><img src="/jlpt-pocket-word.png" width="66" height="66" loading="lazy" alt=""><h3>{e(d['jlpt_name'])}</h3></div><p>{e(d['jlpt_copy'])}</p><a class="button secondary" href="{JLPT}" target="_blank" rel="noopener noreferrer">{e(d['app_cta'])} <span aria-hidden="true">↗</span></a><a class="button secondary" href="{JLPT_GOOGLE_PLAY}" target="_blank" rel="noopener noreferrer">Google Play <span aria-hidden="true">↗</span></a></article>
        <article class="app-card"><div class="app-card-head"><img src="/hsk-pocket-word.png" width="66" height="66" loading="lazy" alt=""><h3>{e(d['hsk_name'])}</h3></div><p>{e(d['hsk_copy'])}</p><a class="button secondary" href="{HSK}" target="_blank" rel="noopener noreferrer">{e(d['app_cta'])} <span aria-hidden="true">↗</span></a><a class="button secondary" href="{HSK_GOOGLE_PLAY}" target="_blank" rel="noopener noreferrer">Google Play <span aria-hidden="true">↗</span></a></article>
      </div>
    </div></section>
    <section class="faq-section"><div class="wrap">
      <div class="section-head"><div class="eyebrow">{e(d['faq_eyebrow'])}</div><h2>{e(d['faq_title'])}</h2></div>
      <div class="faq-list">{faq}</div>
    </div></section>
    <section id="company"><div class="wrap">
      <div class="section-head"><div class="eyebrow">{e(d['company_eyebrow'])}</div><h2>{e(d['company_title'])}</h2><p>{e(d['company_intro'])}</p></div>
      <div class="feature-grid">
        <article class="feature"><h3>{e(d['company_name_label'])}</h3><p>Pocketword</p></article>
        <article class="feature"><h3>{e(d['company_ceo_label'])}</h3><p>Jaelyung Kim</p></article>
        <article class="feature"><h3>{e(d['company_contact_label'])}</h3><p><a href="mailto:pocketword.cs@pocketword.site">pocketword.cs@pocketword.site</a></p></article>
      </div>
    </div></section>
  </main>
  <footer class="site-footer"><div class="wrap footer-inner"><div><p><strong>Pocketword</strong> · {e(d['footer_ceo'])} Jaelyung Kim</p><p class="small"><a href="mailto:pocketword.cs@pocketword.site">pocketword.cs@pocketword.site</a></p><p class="small">© 2026 Pocketword. All rights reserved.</p></div><div class="footer-links"><a href="mailto:pocketword.cs@pocketword.site">{e(d['contact'])}</a><a href="/jlpt/privacy/#{jlpt_policy_anchor}">{e(d['privacy_jlpt'])}</a><a href="/hsk/privacy/#{hsk_policy_anchor}">{e(hsk_policy_label)}</a></div></div></footer>
</body>
</html>
"""


def build():
    for locale, data in LOCALES.items():
        output = ROOT / data["path"].lstrip("/") / "index.html"
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(page(locale, data), encoding="utf-8")
    lines = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for locale in LOCALES:
        lines.append(f'  <url><loc>{url(locale)}</loc>')
        for code in LOCALES:
            lines.append(f'    <xhtml:link rel="alternate" hreflang="{code}" href="{url(code)}"/>')
        lines.append(f'    <xhtml:link rel="alternate" hreflang="x-default" href="{BASE}/"/>')
        lines.append('  </url>')
    for path in ("/jlpt/privacy/", "/hsk/privacy/"):
        lines.append(f'  <url><loc>{BASE}{path}</loc></url>')
    lines.append("</urlset>")
    (ROOT / "sitemap.xml").write_text("\n".join(lines) + "\n", encoding="utf-8")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n", encoding="utf-8")


if __name__ == "__main__":
    build()
