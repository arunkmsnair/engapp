package com.trinity.englishpadikkam

import androidx.compose.foundation.background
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
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.lazy.itemsIndexed
import androidx.compose.foundation.lazy.rememberLazyListState
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.Card
import androidx.compose.material3.CardDefaults
import androidx.compose.material3.LinearProgressIndicator
import androidx.compose.material3.OutlinedButton
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableStateListOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp

private val Mic = Color(0xFFE53935)

// ---------------------------------------------------------------- Speak Challenge

/** Shows Malayalam; the learner says it in English; the app scores it. */
@Composable
fun SpeakChallengeScreen(level: Level, lesson: Lesson, speaker: Speaker, onBack: () -> Unit) {
    var round by remember { mutableIntStateOf(0) }
    val items = remember(round) { lesson.items.filter { it.ml.isNotBlank() }.shuffled().take(10) }
    var i by remember(round) { mutableIntStateOf(0) }
    var reveal by remember(round, i) { mutableStateOf(false) }
    var result by remember(round, i) { mutableStateOf<Pair<Int, String>?>(null) }
    val scores = remember(round) { mutableStateListOf<Int>() }
    var done by remember(round) { mutableStateOf(false) }

    val listen = rememberSpeechInput { heard ->
        val item = items.getOrNull(i) ?: return@rememberSpeechInput
        bestMatch(item.en, heard)?.let { r ->
            // keep the learner's best attempt for this sentence
            if (result == null || r.first > (result?.first ?: 0)) result = r
        }
    }

    Column(Modifier.fillMaxSize()) {
        TopBar("🎤 Speak Challenge", lesson.titleMl, Mic, onBack)
        if (items.isEmpty()) {
            Text("ഈ പാഠത്തിൽ പരിശീലനത്തിന് വാക്യങ്ങളില്ല.", Modifier.padding(24.dp))
        } else if (done) {
            val avg = if (scores.isEmpty()) 0 else scores.sum() / scores.size
            Column(
                Modifier
                    .fillMaxSize()
                    .padding(24.dp),
                horizontalAlignment = Alignment.CenterHorizontally,
                verticalArrangement = Arrangement.spacedBy(14.dp)
            ) {
                Spacer(Modifier.height(30.dp))
                Text(
                    when {
                        avg >= 80 -> "🏆"
                        avg >= 50 -> "👏"
                        else -> "💪"
                    },
                    fontSize = 64.sp
                )
                Text("ശരാശരി സ്കോർ: $avg%", fontSize = 26.sp, fontWeight = FontWeight.Bold)
                Text(
                    when {
                        avg >= 80 -> "അതിഗംഭീരം! നിങ്ങൾ നന്നായി ഇംഗ്ലീഷ് സംസാരിക്കുന്നു."
                        avg >= 50 -> "നല്ലത്! ഒന്നുകൂടി പരിശീലിച്ചാൽ ഇനിയും മെച്ചപ്പെടും."
                        else -> "സാരമില്ല! 🔊 കേട്ട് ആവർത്തിച്ച് പറഞ്ഞ് വീണ്ടും ശ്രമിക്കൂ."
                    },
                    fontSize = 18.sp,
                    textAlign = TextAlign.Center,
                    lineHeight = 28.sp
                )
                Button(
                    onClick = { round++ },
                    modifier = Modifier
                        .fillMaxWidth()
                        .height(56.dp),
                    colors = ButtonDefaults.buttonColors(containerColor = Mic)
                ) { Text("🔁 വീണ്ടും ശ്രമിക്കാം", fontSize = 17.sp) }
                OutlinedButton(
                    onClick = onBack,
                    modifier = Modifier
                        .fillMaxWidth()
                        .height(56.dp)
                ) { Text("📚 പാഠത്തിലേക്ക് മടങ്ങാം", fontSize = 17.sp) }
            }
        } else {
            val item = items[i]
            LinearProgressIndicator(
                progress = { (i + 1f) / items.size },
                modifier = Modifier.fillMaxWidth(),
                color = Mic
            )
            Column(
                Modifier
                    .weight(1f)
                    .verticalScroll(rememberScrollState())
                    .padding(20.dp),
                horizontalAlignment = Alignment.CenterHorizontally,
                verticalArrangement = Arrangement.spacedBy(14.dp)
            ) {
                Text("${i + 1} / ${items.size}", color = Color.Gray)
                Text("ഇത് ഇംഗ്ലീഷിൽ പറയൂ:", fontSize = 17.sp)
                Card(
                    Modifier.fillMaxWidth(),
                    shape = RoundedCornerShape(20.dp),
                    colors = CardDefaults.cardColors(containerColor = level.color.copy(alpha = 0.12f))
                ) {
                    Column(
                        Modifier
                            .fillMaxWidth()
                            .padding(20.dp),
                        horizontalAlignment = Alignment.CenterHorizontally
                    ) {
                        if (item.emoji.isNotBlank()) Text(item.emoji, fontSize = 44.sp)
                        Text(
                            item.ml,
                            fontSize = 24.sp,
                            fontWeight = FontWeight.Bold,
                            textAlign = TextAlign.Center,
                            lineHeight = 34.sp
                        )
                    }
                }
                Button(
                    onClick = { listen("Say it in English") },
                    modifier = Modifier
                        .fillMaxWidth()
                        .height(64.dp),
                    colors = ButtonDefaults.buttonColors(containerColor = Mic)
                ) { Text("🎤 പറയൂ", fontSize = 22.sp) }

                val res = result
                if (res != null) {
                    val (msg, c) = scoreLabel(res.first)
                    Text(msg, color = c, fontWeight = FontWeight.Bold, fontSize = 19.sp)
                    Text("നിങ്ങൾ പറഞ്ഞത്: \"${res.second}\"", color = Color.Gray, textAlign = TextAlign.Center)
                }

                if (reveal || res != null) {
                    Card(
                        Modifier.fillMaxWidth(),
                        colors = CardDefaults.cardColors(containerColor = Color(0xFFE8F5E9))
                    ) {
                        Column(Modifier.padding(16.dp), horizontalAlignment = Alignment.CenterHorizontally) {
                            Text("ശരിയായ ഉത്തരം", fontSize = 13.sp, color = Color.Gray)
                            Text(item.en, fontSize = 22.sp, fontWeight = FontWeight.SemiBold, textAlign = TextAlign.Center)
                            Row {
                                TextButton(onClick = { speaker.speak(item.en) }) { Text("🔊 കേൾക്കാം") }
                                TextButton(onClick = { speaker.speak(item.en, slow = true) }) { Text("🐢 പതുക്കെ") }
                            }
                        }
                    }
                } else {
                    TextButton(onClick = { reveal = true }) { Text("💡 ഉത്തരം കാണിക്കുക") }
                }
            }
            Button(
                onClick = {
                    scores.add(result?.first ?: 0)
                    if (i < items.size - 1) i++ else done = true
                },
                modifier = Modifier
                    .fillMaxWidth()
                    .padding(16.dp)
                    .height(56.dp),
                colors = ButtonDefaults.buttonColors(containerColor = level.color)
            ) { Text(if (i < items.size - 1) "അടുത്തത് ▶" else "ഫലം കാണാം", fontSize = 17.sp) }
        }
    }
}

// ---------------------------------------------------------------- Role Play

/** The learner takes one role in a conversation; the app speaks the other lines. */
@Composable
fun RolePlayScreen(level: Level, lesson: Lesson, speaker: Speaker, onBack: () -> Unit) {
    val speakers = remember { lesson.items.map { it.speaker }.distinct() }
    var role by remember { mutableStateOf<String?>(null) }

    Column(Modifier.fillMaxSize()) {
        TopBar("🎭 റോൾ പ്ലേ", lesson.titleMl, Mic, onBack)
        val me = role
        if (me == null) {
            Column(
                Modifier
                    .fillMaxSize()
                    .padding(20.dp),
                verticalArrangement = Arrangement.spacedBy(14.dp)
            ) {
                Text("ആരായി സംസാരിക്കണം?", fontSize = 22.sp, fontWeight = FontWeight.Bold)
                Text(
                    "നിങ്ങൾ തിരഞ്ഞെടുക്കുന്ന ആളുടെ വരികൾ നിങ്ങൾ 🎤 വഴി പറയണം. മറ്റുള്ളവരുടെ വരികൾ ആപ്പ് വായിക്കും.",
                    fontSize = 16.sp,
                    lineHeight = 24.sp,
                    color = Color.DarkGray
                )
                speakers.forEach { sp ->
                    val ch = Cast.find(sp)
                    Button(
                        onClick = { role = sp },
                        modifier = Modifier
                            .fillMaxWidth()
                            .height(60.dp),
                        colors = ButtonDefaults.buttonColors(containerColor = level.color)
                    ) { Text("${ch?.emoji ?: "🙂"}  $sp", fontSize = 19.sp) }
                }
            }
        } else {
            RolePlayRun(level, lesson, me, speaker) { role = null }
        }
    }
}

@Composable
private fun RolePlayRun(level: Level, lesson: Lesson, me: String, speaker: Speaker, onRestart: () -> Unit) {
    val lines = lesson.items
    var step by remember { mutableIntStateOf(0) }
    var reveal by remember(step) { mutableStateOf(false) }
    var result by remember(step) { mutableStateOf<Pair<Int, String>?>(null) }
    val scores = remember { mutableStateListOf<Int>() }
    val listState = rememberLazyListState()
    val finished = step >= lines.size

    val listen = rememberSpeechInput { heard ->
        val line = lines.getOrNull(step) ?: return@rememberSpeechInput
        bestMatch(line.en, heard)?.let { r ->
            if (result == null || r.first > (result?.first ?: 0)) result = r
        }
    }

    LaunchedEffect(step) {
        if (step < lines.size) {
            listState.animateScrollToItem(step)
            val line = lines[step]
            if (line.speaker != me) speaker.speak(line.en, pitch = Cast.find(line.speaker)?.pitch ?: 1.0f)
        }
    }

    Column(Modifier.fillMaxSize()) {
        Text(
            "നിങ്ങൾ: ${Cast.find(me)?.emoji ?: ""} $me",
            Modifier
                .fillMaxWidth()
                .background(Mic.copy(alpha = 0.1f))
                .padding(10.dp),
            textAlign = TextAlign.Center,
            fontWeight = FontWeight.Bold
        )
        LazyColumn(
            state = listState,
            modifier = Modifier.weight(1f),
            contentPadding = PaddingValues(12.dp),
            verticalArrangement = Arrangement.spacedBy(10.dp)
        ) {
            itemsIndexed(lines.take(minOf(step + 1, lines.size))) { idx, line ->
                val mine = line.speaker == me
                val current = idx == step
                val ch = Cast.find(line.speaker)
                Row(
                    Modifier.fillMaxWidth(),
                    horizontalArrangement = if (mine) Arrangement.End else Arrangement.Start
                ) {
                    Column(
                        Modifier
                            .fillMaxWidth(0.88f)
                            .clip(RoundedCornerShape(18.dp))
                            .background(if (mine) Mic.copy(alpha = 0.10f) else Color.White)
                            .padding(14.dp)
                    ) {
                        Text("${ch?.emoji ?: ""} ${line.speaker}", fontSize = 13.sp, fontWeight = FontWeight.Bold, color = level.color)
                        if (mine && current && !reveal && result == null) {
                            Text(line.ml, fontSize = 18.sp, fontWeight = FontWeight.SemiBold, lineHeight = 26.sp)
                            Text("👆 ഇത് ഇംഗ്ലീഷിൽ പറയൂ", fontSize = 13.sp, color = Mic)
                        } else {
                            Text(line.en, fontSize = 18.sp, fontWeight = FontWeight.SemiBold)
                            Text(line.ml, fontSize = 15.sp, color = Color.DarkGray, lineHeight = 22.sp)
                        }
                        if (!mine) {
                            TextButton(onClick = {
                                speaker.speak(line.en, pitch = ch?.pitch ?: 1.0f)
                            }) { Text("🔊 വീണ്ടും") }
                        }
                    }
                }
            }
            if (finished) {
                item {
                    val avg = if (scores.isEmpty()) 0 else scores.sum() / scores.size
                    Card(
                        Modifier.fillMaxWidth(),
                        colors = CardDefaults.cardColors(containerColor = Color(0xFFE8F5E9))
                    ) {
                        Column(Modifier.padding(18.dp), horizontalAlignment = Alignment.CenterHorizontally) {
                            Text("🎉 സംഭാഷണം പൂർത്തിയായി!", fontSize = 20.sp, fontWeight = FontWeight.Bold)
                            Text("നിങ്ങളുടെ ശരാശരി സ്കോർ: $avg%", fontSize = 17.sp)
                        }
                    }
                }
            }
        }

        if (finished) {
            Row(
                Modifier
                    .fillMaxWidth()
                    .padding(12.dp),
                horizontalArrangement = Arrangement.spacedBy(10.dp)
            ) {
                OutlinedButton(onClick = onRestart, modifier = Modifier
                    .weight(1f)
                    .height(56.dp)) { Text("🔁 വേറെ റോൾ") }
                Button(
                    onClick = {
                        scores.clear()
                        step = 0
                    },
                    modifier = Modifier
                        .weight(1f)
                        .height(56.dp),
                    colors = ButtonDefaults.buttonColors(containerColor = Mic)
                ) { Text("▶ വീണ്ടും") }
            }
        } else {
            val line = lines[step]
            val mine = line.speaker == me
            Column(Modifier.padding(12.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
                if (mine) {
                    val res = result
                    if (res != null) {
                        val (msg, c) = scoreLabel(res.first)
                        Text(msg, color = c, fontWeight = FontWeight.Bold, fontSize = 17.sp)
                        Text("നിങ്ങൾ പറഞ്ഞത്: \"${res.second}\"", color = Color.Gray, fontSize = 13.sp)
                    }
                    Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                        Button(
                            onClick = { listen(line.ml) },
                            modifier = Modifier
                                .weight(1f)
                                .height(56.dp),
                            colors = ButtonDefaults.buttonColors(containerColor = Mic)
                        ) { Text("🎤 പറയൂ", fontSize = 18.sp) }
                        if (!reveal && res == null) {
                            OutlinedButton(onClick = {
                                reveal = true
                                speaker.speak(line.en)
                            }, modifier = Modifier.height(56.dp)) { Text("💡 സഹായം") }
                        }
                    }
                }
                Button(
                    onClick = {
                        if (mine) scores.add(result?.first ?: 0)
                        step++
                    },
                    modifier = Modifier
                        .fillMaxWidth()
                        .height(52.dp),
                    colors = ButtonDefaults.buttonColors(containerColor = level.color)
                ) { Text(if (mine && result == null) "ഒഴിവാക്കി തുടരുക ▶" else "തുടരുക ▶", fontSize = 16.sp) }
            }
        }
    }
}

// ---------------------------------------------------------------- Search

private data class Hit(val level: Level, val lesson: Lesson, val item: Item)

@Composable
fun SearchScreen(
    levels: List<Level>,
    speaker: Speaker,
    onOpen: (Level, Lesson) -> Unit,
    onBack: () -> Unit
) {
    var query by remember { mutableStateOf("") }
    val all = remember(levels) {
        levels.flatMap { l -> l.lessons.flatMap { ls -> ls.items.map { Hit(l, ls, it) } } }
    }
    val q = query.trim()
    val results = remember(q) {
        if (q.length < 2) emptyList()
        else all.filter { h ->
            h.item.en.contains(q, ignoreCase = true) || h.item.ml.contains(q) ||
                h.item.ex.contains(q, ignoreCase = true) || h.item.exMl.contains(q)
        }.distinctBy { it.item.en + "|" + it.item.ml }.take(150)
    }

    Column(Modifier.fillMaxSize()) {
        TopBar("🔍 തിരയുക", "English അല്ലെങ്കിൽ മലയാളത്തിൽ", Primary, onBack)
        OutlinedTextField(
            value = query,
            onValueChange = { query = it },
            modifier = Modifier
                .fillMaxWidth()
                .padding(12.dp),
            singleLine = true,
            placeholder = { Text("ഉദാ: would, വിശക്കുന്നു, bus…") }
        )
        if (q.length >= 2) {
            Text(
                "${results.size} ഫലങ്ങൾ",
                Modifier.padding(horizontal = 16.dp),
                color = Color.Gray,
                fontSize = 13.sp
            )
        }
        LazyColumn(
            contentPadding = PaddingValues(12.dp),
            verticalArrangement = Arrangement.spacedBy(8.dp)
        ) {
            items(results) { h ->
                Card(
                    Modifier
                        .fillMaxWidth()
                        .clip(RoundedCornerShape(14.dp))
                        .clickable { speaker.speak(h.item.en) },
                    shape = RoundedCornerShape(14.dp),
                    colors = CardDefaults.cardColors(containerColor = Color.White),
                    elevation = CardDefaults.cardElevation(1.dp)
                ) {
                    Column(Modifier.padding(14.dp)) {
                        Text("🔊 ${h.item.en}", fontSize = 18.sp, fontWeight = FontWeight.SemiBold)
                        Text(h.item.ml, fontSize = 15.sp, color = Color.DarkGray, lineHeight = 22.sp)
                        if (h.item.ex.isNotBlank()) {
                            Text(h.item.ex, fontSize = 14.sp, color = h.level.color)
                        }
                        TextButton(onClick = { onOpen(h.level, h.lesson) }) {
                            Text("📖 ${h.lesson.titleMl} – ${h.level.titleMl}", fontSize = 12.sp)
                        }
                    }
                }
            }
        }
    }
}
