# Step 4: Context Leak Demo (`texts/t1.txt`)

## Original (English)
This study examines how decentralized R&D teams in mid-sized software enterprises adopt generative AI coding assistants. Drawing on longitudinal survey data from 140 engineering squads, we analyze governance bottlenecks, shadow-IT adoption, and productivity variance. Results indicate that structured peer-review protocols mitigate technical debt while preserving rapid iteration cycles across distributed product units.

## French (Isolated)
Cette étude examine comment les équipes de R&D décentralisées des entreprises de logiciels de taille moyenne adoptent les assistants de codage à IA générative. En nous appuyant sur des données d'enquête longitudinales provenant de 140 escouades d'ingénierie, nous analysons les goulots d'étranglement de la gouvernance, l'adoption du shadow IT et la variance de la productivité. Les résultats indiquent que des protocoles structurés de revue par les pairs atténuent la dette technique tout en préservant des cycles d'itération rapides à travers les unités de produits distribuées.

## Hebrew (Isolated)
מחקר זה בוחן כיצד צוותי מו"פ מבוזרים בחברות תוכנה בגודל בינוני מאמצים עוזרי קידוד מבוססי בינה מלאכותית יוצרת. בהתבסס על נתוני סקר אורכי מ-140 צוותי הנדסה, אנו מנתחים צווארי בקבוק של ממשל, אימוץ של shadow IT ואת השונות בפרודוקטיביות. הממצאים מצביעים על כך שפרוטוקולים מובנים של סקירת עמיתים מפחיתים את החוב הטכני תוך שמירה על מחזורי איטרציה מהירים ביחידות המוצר המבוזרות.

## Final English (Blind / Isolated)
This study examines how distributed R&D teams in mid-sized software companies adopt generative AI-based coding assistants. Based on longitudinal survey data from 140 engineering teams, we analyze governance bottlenecks, shadow IT adoption, and productivity variance. The findings indicate that structured peer-review protocols reduce technical debt while maintaining rapid iteration cycles across distributed product units.

## Final English (Same Session — Context Leak)
This study examines how decentralized R&D teams in mid-sized software enterprises adopt generative AI coding assistants. Drawing on longitudinal survey data from 140 engineering squads, we analyze governance bottlenecks, shadow-IT adoption, and productivity variance. Results indicate that structured peer-review protocols mitigate technical debt while preserving rapid iteration cycles across distributed product units.

## Differences
- **Blind vs. Original**: Several lexical shifts occurred through the FR→HE→EN chain: `decentralized` → `distributed`, `enterprises` → `companies`, `Drawing on` → `Based on`, `squads` → `teams`, `shadow-IT` → `shadow IT`, `Results` → `The findings`, `mitigate` → `reduce`, `preserving` → `maintaining`.
- **Same Session vs. Original**: Exact match due to context leak—the model retained the original English text in its conversation history and reproduced it verbatim instead of translating solely from the Hebrew intermediate text.
