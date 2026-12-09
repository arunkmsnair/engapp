package com.trinity.englishpadikkam

import android.content.Context
import androidx.compose.ui.graphics.Color
import org.json.JSONArray
import org.json.JSONObject

/** One card / one example / one conversation line. */
data class Item(
    val en: String,
    val ml: String,
    val pron: String,
    val emoji: String,
    val ex: String,
    val exMl: String,
    val speaker: String
)

/** type = "cards" | "grammar" | "conversation" */
data class Lesson(
    val id: String,
    val title: String,
    val titleMl: String,
    val type: String,
    val emoji: String,
    val intro: String,
    val tips: List<String>,
    val items: List<Item>
)

data class Level(
    val id: Int,
    val title: String,
    val titleMl: String,
    val subtitle: String,
    val color: Color,
    val lessons: List<Lesson>,
    val group: String = ""
)

/** A story character (family member or supporting role) used in conversations. */
data class StoryCharacter(
    val name: String,
    val aliases: List<String>,
    val nameMl: String,
    val role: String,
    val roleMl: String,
    val emoji: String,
    val bio: String,
    val bioMl: String,
    val pitch: Float,
    val main: Boolean
)

object Cast {
    var all: List<StoryCharacter> = emptyList()
        private set
    private var index: Map<String, StoryCharacter> = emptyMap()

    fun set(list: List<StoryCharacter>) {
        all = list
        index = list.flatMap { c -> (c.aliases + c.name).map { it.trim().lowercase() to c } }.toMap()
    }

    fun find(name: String): StoryCharacter? = index[name.trim().lowercase()]
}

/** All lesson content lives in app/src/main/assets/lessons.json */
object ContentRepo {
    fun load(context: Context): List<Level> {
        val text = context.assets.open("lessons.json").bufferedReader(Charsets.UTF_8).use { it.readText() }
        val root = JSONObject(text)
        val chars = root.optJSONArray("characters")
        if (chars != null) {
            Cast.set(List(chars.length()) { i -> parseCharacter(chars.getJSONObject(i)) })
        }
        val arr = root.getJSONArray("levels")
        return List(arr.length()) { i -> parseLevel(arr.getJSONObject(i)) }
    }

    private fun parseCharacter(o: JSONObject) = StoryCharacter(
        name = o.getString("name"),
        aliases = strings(o.optJSONArray("aliases")),
        nameMl = o.optString("nameMl"),
        role = o.optString("role"),
        roleMl = o.optString("roleMl"),
        emoji = o.optString("emoji"),
        bio = o.optString("bio"),
        bioMl = o.optString("bioMl"),
        pitch = o.optDouble("pitch", 1.0).toFloat(),
        main = o.optBoolean("main", false)
    )

    private fun strings(a: JSONArray?): List<String> =
        if (a == null) emptyList() else List(a.length()) { i -> a.getString(i) }

    private fun parseLevel(o: JSONObject): Level {
        val ls = o.getJSONArray("lessons")
        return Level(
            id = o.getInt("id"),
            title = o.getString("title"),
            titleMl = o.getString("titleMl"),
            subtitle = o.optString("subtitle"),
            color = Color(android.graphics.Color.parseColor(o.getString("color"))),
            lessons = List(ls.length()) { i -> parseLesson(ls.getJSONObject(i)) },
            group = o.optString("group")
        )
    }

    private fun parseLesson(o: JSONObject): Lesson {
        val its = o.getJSONArray("items")
        return Lesson(
            id = o.getString("id"),
            title = o.getString("title"),
            titleMl = o.getString("titleMl"),
            type = o.optString("type", "cards"),
            emoji = o.optString("emoji"),
            intro = o.optString("intro"),
            tips = strings(o.optJSONArray("tips")),
            items = List(its.length()) { i -> parseItem(its.getJSONObject(i)) }
        )
    }

    private fun parseItem(o: JSONObject) = Item(
        en = o.getString("en"),
        ml = o.optString("ml"),
        pron = o.optString("pron"),
        emoji = o.optString("emoji"),
        ex = o.optString("ex"),
        exMl = o.optString("exMl"),
        speaker = o.optString("speaker")
    )
}

data class AppSettings(
    val rate: Float = 0.85f,
    val showPron: Boolean = true,
    val textScale: Float = 1.0f,
    val indianAccent: Boolean = true,
    val autoPlay: Boolean = true
)

/** Progress (stars per lesson) and settings, saved on the phone. */
class Store(context: Context) {
    private val p = context.getSharedPreferences("english_padikkam", Context.MODE_PRIVATE)

    fun stars(id: String): Int = p.getInt("stars_$id", 0)

    fun saveStars(id: String, s: Int) {
        if (s > stars(id)) p.edit().putInt("stars_$id", s).apply()
    }

    fun loadSettings() = AppSettings(
        rate = p.getFloat("rate", 0.85f),
        showPron = p.getBoolean("pron", true),
        textScale = p.getFloat("scale", 1.0f),
        indianAccent = p.getBoolean("indian", true),
        autoPlay = p.getBoolean("auto", true)
    )

    fun saveSettings(s: AppSettings) {
        p.edit()
            .putFloat("rate", s.rate)
            .putBoolean("pron", s.showPron)
            .putFloat("scale", s.textScale)
            .putBoolean("indian", s.indianAccent)
            .putBoolean("auto", s.autoPlay)
            .apply()
    }
}

data class Question(
    val prompt: String,
    val emoji: String,
    val promptIsEnglish: Boolean,
    val options: List<String>,
    val answer: String,
    val speakText: String
)

/** Builds up to 8 questions: alternates English→Malayalam and Malayalam→English. */
fun buildQuiz(lesson: Lesson, level: Level): List<Question> {
    val pool = lesson.items.filter { it.ml.isNotBlank() }
    val extra = level.lessons.flatMap { it.items }.filter { it.ml.isNotBlank() }
    return pool.shuffled().take(8).mapIndexed { i, item ->
        val enToMl = i % 2 == 0
        fun pick(x: Item) = if (enToMl) x.ml else x.en
        val answer = pick(item)
        val distract = (pool.shuffled() + extra.shuffled())
            .map { pick(it) }
            .filter { it != answer }
            .distinct()
            .take(3)
        Question(
            prompt = if (enToMl) item.en else item.ml,
            emoji = item.emoji,
            promptIsEnglish = enToMl,
            options = (distract + answer).shuffled(),
            answer = answer,
            speakText = item.en
        )
    }
}

fun starsFor(score: Int, total: Int): Int {
    if (total == 0) return 0
    val pct = score * 100 / total
    return when {
        pct >= 90 -> 3
        pct >= 70 -> 2
        pct >= 40 -> 1
        else -> 0
    }
}

private fun words(s: String): List<String> =
    s.lowercase().replace(Regex("[^a-z0-9' ]"), " ").split(Regex("\\s+")).filter { it.isNotBlank() }

/** Percentage of target words the learner said correctly. */
fun similarity(target: String, heard: String): Int {
    val wa = words(target)
    val heardWords = words(heard)
    if (wa.isEmpty() || heardWords.isEmpty()) return 0
    val remaining = heardWords.toMutableList()
    var hit = 0
    for (w in wa) {
        val i = remaining.indexOf(w)
        if (i >= 0) {
            hit++
            remaining.removeAt(i)
        }
    }
    return hit * 100 / maxOf(wa.size, heardWords.size)
}
