-- ضع هذا في AnkaBot عند اكتشاف Archmonster
-- الشكل: ARCHMONSTER|اسم الوحش|[X, Y]

local WEBHOOK_URL = "ضع_رابط_webhook_هنا"

local function notifyArchMonster(monsterName, mapInfo)
    local https = require("ssl.https")
    local ltn12 = require("ltn12")

    local message = "ARCHMONSTER|" .. (monsterName or "Unknown") .. "|" .. (mapInfo or "Unknown")

    local body = '{"content":"' .. message .. '"}'
    local response = {}

    https.request({
        url = WEBHOOK_URL,
        method = "POST",
        headers = {
            ["Content-Type"] = "application/json",
            ["Content-Length"] = #body
        },
        source = ltn12.source.string(body),
        sink = ltn12.sink.table(response)
    })

    print("[AnkaBot] تم إرسال تنبيه Archmonster ✅")
end

-- مثال الاستخدام:
-- notifyArchMonster("Minotoror", "[5, -17]")
