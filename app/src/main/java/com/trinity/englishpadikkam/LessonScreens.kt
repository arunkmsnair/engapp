package com.trinity.englishpadikkam

import android.app.Activity
import android.content.ActivityNotFoundException
import android.content.Intent
import android.speech.RecognizerIntent
import android.widget.Toast
import androidx.activity.compose.rememberLauncherForActivityResult
import androidx.activity.result.contract.ActivityResultContracts
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.itemsIndexed
import androidx.compose.foundation.lazy.rememberLazyListState
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.Card
import androidx.compose.material3.CardDefaults
import androidx.compose.material3.HorizontalDivider
import androidx.compose.material3.LinearProgressIndicator
import androidx.compose.material3.OutlinedButton
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.DisposableEffect
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.key
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberUpdatedState
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import kotlinx.coroutines.delay

@Composable
fun LessonScreen(
    level: Level,
    lesson: Lesson,
    settings: AppSettings,
    speaker: Speaker,
    onQuiz: () -> Unit,
    onSpeak: () -> Unit,
    onRole: () -> Unit,
    onBack: () -> Unit
) {
    if (lesson.type == "conversation") {
        ConversationLesson(level, lesson, settings, speaker, onQuiz, onRole, onBack)
    } else {
        CardsLesson(level, lesson, settings, speaker, onQuiz, onSpeak, onBack)
    }
}

// ---------------------------------------------------------------- cards / grammar

@Composable
fun CardsLesson(
    level: Level,
    lesson: Lesson,
    settings: AppSettings,
    speaker: Speaker,
    onQuiz: () -> Unit,
    onSpeak: () -> Unit,
    onBack: () -> Unit
) {
    val hasIntro = lesson.intro.isNotBlank() || lesson.tips.isNotEmpty()
    var showIntro by remember { mutableStateOf(hasIntro) }
    var index by remember { mutableIntStateOf(0) }
    val n = lesson.items.size

    Column(Modifier.fillMaxSize()) {
        TopBar(lesson.titleMl, lesson.title, level.color, onBack)

        if (showIntro || n == 0) {
            IntroView(lesson, level.color) { showIntro = false }
        } else {
            val item = lesson.items[index]
            LaunchedEffect(index) {
                if (settings.autoPlay) {
                    delay(300)
                    speaker.speak(item.en)
                }
            }
            LinearProgressIndicator(
                progress = { (index + 1f) / n },
                modifier = Modifier.fillMaxWidth(),
                color = level.color
            )
            Text(
                "${index + 1} / $n",
                Modifier
                    .fillMaxWidth()
                    .padding(top = 6.dp),
                textAlign = TextAlign.Center,
                color = Color.Gray
            )
            key(index) {
                Column(
                    Modifier
                        .weight(1f)
                        .verticalScroll(rememberScrollState())
                        .padding(16.dp),
                    horizontalAlignment = Alignment.CenterHorizontally
                ) {
                    WordCard(item, level.color, settings, speaker)
                }
            }
            Row(
                Modifier
                    .fillMaxWidth()
                    .padding(16.dp),
                horizontalArrangement = Arrangement.spacedBy(12.dp)
            ) {
                OutlinedButton(
                    onClick = { if (index > 0) index-- else if (hasIntro) showIntro = true },
                    enabled = index > 0 || hasIntro,
                    modifier = Modifier
                        .weight(1f)
                        .height(56.dp)
                ) { Text("◀ മുമ്പത്തെ") }
                if (index < n - 1) {
                    Button(
                        onClick = { index++ },
                        modifier = Modifier
                            .weight(1f)
                            .height(56.dp),
                        colors = ButtonDefaults.buttonColors(containerColor = level.color)
                    ) { Text("അടുത്തത് ▶") }
                } else {
                    Button(
                        onClick = onQuiz,
                        modifier = Modifier
                            .weight(1f)
                            .height(56.dp),
                        colors = ButtonDefaults.buttonColors(containerColor = Color(0xFFFF9800))
                    ) { Text("📝 ക്വിസ്") }
                }
            }
            if (index == n - 1) {
                Button(
                    onClick = onSpeak,
                    modifier = Modifier
                        .fillMaxWidth()
                        .padding(start = 16.dp, end = 16.dp, bottom = 16.dp)
                        .height(56.dp),
                    colors = ButtonDefaults.buttonColors(containerColor = Color(0xFFE53935))
                ) { Text("🎤 Speak Challenge – മലയാളം നോക്കി ഇംഗ്ലീഷിൽ പറയൂ", fontSize = 15.sp) }
            }
        }
    }
}

@Composable
private fun IntroView(lesson: Lesson, color: Color, onStart: () -> Unit) {
    Column(
        Modifier
            .fillMaxSize()
            .verticalScroll(rememberScrollState())
            .padding(20.dp),
        verticalArrangement = Arrangement.spacedBy(12.dp)
    ) {
        Text(lesson.emoji, fontSize = 56.sp)
        Text(lesson.title, fontSize = 24.sp, fontWeight = FontWeight.Bold, color = color)
        if (lesson.intro.isNotBlank()) {
            Text(lesson.intro, fontSize = 18.sp, lineHeight = 28.sp)
        }
        if (lesson.tips.isNotEmpty()) {
            Text("ഓർത്തിരിക്കാൻ:", fontSize = 18.sp, fontWeight = FontWeight.Bold)
            lesson.tips.forEach { tip ->
                Card(
                    Modifier.fillMaxWidth(),
                    colors = CardDefaults.cardColors(containerColor = color.copy(alpha = 0.10f))
                ) {
                    Text("✅ $tip", Modifier.padding(14.dp), fontSize = 16.sp, lineHeight = 24.sp)
                }
            }
        }
        Spacer(Modifier.height(8.dp))
        Button(
            onClick = onStart,
            modifier = Modifier
                .fillMaxWidth()
                .height(56.dp),
            colors = ButtonDefaults.buttonColors(containerColor = color)
        ) { Text("തുടങ്ങാം ▶", fontSize = 18.sp) }
    }
}

@Composable
private fun WordCard(item: Item, color: Color, settings: AppSettings, speaker: Speaker) {
    Card(
        Modifier.fillMaxWidth(),
        shape = RoundedCornerShape(24.dp),
        colors = CardDefaults.cardColors(containerColor = Color.White),
        elevation = CardDefaults.cardElevation(4.dp)
    ) {
        Column(
            Modifier
                .fillMaxWidth()
                .padding(22.dp),
            horizontalAlignment = Alignment.CenterHorizontally
        ) {
            if (item.emoji.isNotBlank()) Text(item.emoji, fontSize = 72.sp)
            val enSize = when {
                item.en.length < 12 -> 44.sp
                item.en.length < 30 -> 30.sp
                else -> 24.sp
            }
            Text(
                item.en,
                fontSize = enSize,
                fontWeight = FontWeight.Bold,
                color = color,
                textAlign = TextAlign.Center
            )
            if (settings.showPron && item.pron.isNotBlank()) {
                Text("🗣 ${item.pron}", fontSize = 18.sp, color = Color.Gray, textAlign = TextAlign.Center)
            }
            Spacer(Modifier.height(8.dp))
            Text(
                item.ml,
                fontSize = 22.sp,
                fontWeight = FontWeight.Medium,
                textAlign = TextAlign.Center,
                lineHeight = 32.sp
            )
            Spacer(Modifier.height(16.dp))
            Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                Button(
                    onClick = { speaker.speak(item.en) },
                    colors = ButtonDefaults.buttonColors(containerColor = color)
                ) { Text("🔊 കേൾക്കാം") }
                OutlinedButton(onClick = { speaker.speak(item.en, slow = true) }) { Text("🐢 പതുക്കെ") }
            }
            Spacer(Modifier.height(8.dp))
            SpeakPractice(target = item.en)

            if (item.ex.isNotBlank()) {
                HorizontalDivider(Modifier.padding(vertical = 16.dp))
                Text("ഉദാഹരണം", fontSize = 14.sp, color = Color.Gray)
                Text(item.ex, fontSize = 22.sp, fontWeight = FontWeight.SemiBold, textAlign = TextAlign.Center)
                if (item.exMl.isNotBlank()) {
                    Text(
                        item.exMl,
                        fontSize = 18.sp,
                        color = Color.DarkGray,
                        textAlign = TextAlign.Center,
                        lineHeight = 28.sp
                    )
                }
                TextButton(onClick = { speaker.speak(item.ex) }) { Text("🔊 വാക്യം കേൾക്കാം") }
                SpeakPractice(target = item.ex)
            }
        }
    }
}

// ---------------------------------------------------------------- conversation

@Composable
fun ConversationLesson(
    level: Level,
    lesson: Lesson,
    settings: AppSettings,
    speaker: Speaker,
    onQuiz: () -> Unit,
    onRole: () -> Unit,
    onBack: () -> Unit
) {
    val first = lesson.items.firstOrNull()?.speaker ?: ""
    var playing by remember { mutableIntStateOf(-1) }
    var showMl by remember { mutableStateOf(true) }
    val listState = rememberLazyListState()

    DisposableEffect(Unit) {
        speaker.onLine = { playing = it }
        onDispose { speaker.onLine = null }
    }
    LaunchedEffect(playing) {
        // +1 because the first list item is the intro note
        if (playing >= 0) listState.animateScrollToItem(playing + 1)
    }

    Column(Modifier.fillMaxSize()) {
        TopBar(lesson.titleMl, lesson.title, level.color, onBack)
        Row(
            Modifier
                .fillMaxWidth()
                .padding(12.dp),
            horizontalArrangement = Arrangement.spacedBy(10.dp)
        ) {
            Button(
                onClick = {
                    if (playing >= 0) speaker.stop() else speaker.playConversation(lesson.items, first)
                },
                modifier = Modifier.weight(1f),
                colors = ButtonDefaults.buttonColors(containerColor = level.color)
            ) { Text(if (playing >= 0) "⏹ നിർത്തുക" else "▶ മുഴുവൻ കേൾക്കാം") }
            OutlinedButton(onClick = { showMl = !showMl }, modifier = Modifier.weight(1f)) {
                Text(if (showMl) "മലയാളം മറയ്ക്കുക" else "മലയാളം കാണിക്കുക")
            }
        }
        LazyColumn(
            state = listState,
            modifier = Modifier.weight(1f),
            contentPadding = PaddingValues(12.dp),
            verticalArrangement = Arrangement.spacedBy(10.dp)
        ) {
            item {
                if (lesson.intro.isNotBlank()) {
                    Card(
                        Modifier.fillMaxWidth(),
                        colors = CardDefaults.cardColors(containerColor = Color(0xFFFFF8E1))
                    ) {
                        Text(
                            "${lesson.emoji} ${lesson.intro}",
                            Modifier.padding(14.dp),
                            fontSize = 16.sp,
                            lineHeight = 24.sp
                        )
                    }
                }
            }
            itemsIndexed(lesson.items) { i, line ->
                Bubble(
                    line = line,
                    isLeft = line.speaker == first,
                    active = i == playing,
                    showMl = showMl,
                    showPron = settings.showPron,
                    color = level.color,
                    speaker = speaker
                )
            }
        }
        Row(
            Modifier
                .fillMaxWidth()
                .padding(12.dp),
            horizontalArrangement = Arrangement.spacedBy(10.dp)
        ) {
            Button(
                onClick = onRole,
                modifier = Modifier
                    .weight(1f)
                    .height(56.dp),
                colors = ButtonDefaults.buttonColors(containerColor = Color(0xFFE53935))
            ) { Text("🎭 റോൾ പ്ലേ", fontSize = 16.sp) }
            Button(
                onClick = onQuiz,
                modifier = Modifier
                    .weight(1f)
                    .height(56.dp),
                colors = ButtonDefaults.buttonColors(containerColor = Color(0xFFFF9800))
            ) { Text("📝 ക്വിസ്", fontSize = 16.sp) }
        }
    }
}

@Composable
private fun Bubble(
    line: Item,
    isLeft: Boolean,
    active: Boolean,
    showMl: Boolean,
    showPron: Boolean,
    color: Color,
    speaker: Speaker
) {
    val shape = RoundedCornerShape(
        topStart = if (isLeft) 4.dp else 18.dp,
        topEnd = if (isLeft) 18.dp else 4.dp,
        bottomStart = 18.dp,
        bottomEnd = 18.dp
    )
    val ch = Cast.find(line.speaker)
    val pitch = ch?.pitch ?: 1.0f
    val bg = when {
        active -> color.copy(alpha = 0.25f)
        isLeft -> Color.White
        else -> color.copy(alpha = 0.10f)
    }
    Row(
        Modifier.fillMaxWidth(),
        horizontalArrangement = if (isLeft) Arrangement.Start else Arrangement.End
    ) {
        Column(
            Modifier
                .fillMaxWidth(0.88f)
                .clip(shape)
                .background(bg)
                .then(if (active) Modifier.border(2.dp, color, shape) else Modifier)
                .clickable { speaker.speak(line.en, pitch = pitch) }
                .padding(14.dp)
        ) {
            val label = if (ch != null && ch.emoji.isNotBlank()) "${ch.emoji} ${line.speaker}" else line.speaker
            Text(label, fontSize = 14.sp, fontWeight = FontWeight.Bold, color = color)
            Text(line.en, fontSize = 19.sp, fontWeight = FontWeight.SemiBold)
            if (showPron && line.pron.isNotBlank()) {
                Text("🗣 ${line.pron}", fontSize = 14.sp, color = Color.Gray)
            }
            if (showMl && line.ml.isNotBlank()) {
                Text(line.ml, fontSize = 16.sp, color = Color.DarkGray, lineHeight = 24.sp)
            }
            Row(verticalAlignment = Alignment.CenterVertically) {
                TextButton(onClick = { speaker.speak(line.en, pitch = pitch) }) { Text("🔊") }
                TextButton(onClick = { speaker.speak(line.en, slow = true, pitch = pitch) }) { Text("🐢") }
                SpeakPractice(target = line.en, compact = true)
            }
        }
    }
}

// ---------------------------------------------------------------- speaking practice

/** Returns a function that opens the phone's speech recogniser; results go to [onResult]. */
@Composable
fun rememberSpeechInput(onResult: (List<String>) -> Unit): (String) -> Unit {
    val ctx = LocalContext.current
    val callback = rememberUpdatedState(onResult)
    val launcher = rememberLauncherForActivityResult(ActivityResultContracts.StartActivityForResult()) { r ->
        if (r.resultCode == Activity.RESULT_OK) {
            callback.value(r.data?.getStringArrayListExtra(RecognizerIntent.EXTRA_RESULTS) ?: arrayListOf())
        }
    }
    return remember(launcher) {
        { prompt: String ->
            val intent = Intent(RecognizerIntent.ACTION_RECOGNIZE_SPEECH).apply {
                putExtra(RecognizerIntent.EXTRA_LANGUAGE_MODEL, RecognizerIntent.LANGUAGE_MODEL_FREE_FORM)
                putExtra(RecognizerIntent.EXTRA_LANGUAGE, "en-IN")
                putExtra(RecognizerIntent.EXTRA_MAX_RESULTS, 5)
                putExtra(RecognizerIntent.EXTRA_PROMPT, prompt)
            }
            try {
                launcher.launch(intent)
            } catch (e: ActivityNotFoundException) {
                Toast.makeText(
                    ctx,
                    "ഈ ഫോണിൽ ശബ്ദം തിരിച്ചറിയാനുള്ള സൗകര്യം ഇല്ല. Google ആപ്പ് ഇൻസ്റ്റാൾ ചെയ്യുക.",
                    Toast.LENGTH_LONG
                ).show()
            }
        }
    }
}

/** Best match among the recogniser's guesses: (score %, heard text). */
fun bestMatch(target: String, heard: List<String>): Pair<Int, String>? {
    val best = heard.maxByOrNull { similarity(target, it) } ?: return null
    return similarity(target, best) to best
}

fun scoreLabel(score: Int): Pair<String, Color> = when {
    score >= 80 -> "🎉 മികച്ചത്! ($score%)" to Color(0xFF2E7D32)
    score >= 50 -> "👍 ഏകദേശം ശരി ($score%)" to Color(0xFFEF6C00)
    else -> "🔁 ഒന്നുകൂടി ശ്രമിക്കൂ ($score%)" to Color(0xFFC62828)
}

/** Mic button that scores what the learner said against [target]. */
@Composable
fun SpeakPractice(target: String, compact: Boolean = false) {
    var result by remember(target) { mutableStateOf<Pair<Int, String>?>(null) }
    val listen = rememberSpeechInput { heard -> bestMatch(target, heard)?.let { result = it } }
    val start: () -> Unit = { listen("Say: $target") }
    Column(horizontalAlignment = Alignment.CenterHorizontally) {
        if (compact) {
            TextButton(onClick = start) { Text("🎤") }
        } else {
            OutlinedButton(onClick = start) { Text("🎤 പറഞ്ഞു നോക്കൂ") }
        }
        val res = result
        if (res != null) {
            val (msg, c) = scoreLabel(res.first)
            Text(msg, color = c, fontWeight = FontWeight.Bold, fontSize = if (compact) 13.sp else 16.sp)
            if (!compact) {
                Text("കേട്ടത്: \"${res.second}\"", fontSize = 13.sp, color = Color.Gray, textAlign = TextAlign.Center)
            }
        }
    }
}
