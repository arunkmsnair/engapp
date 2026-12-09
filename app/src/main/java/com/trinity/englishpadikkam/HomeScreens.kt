package com.trinity.englishpadikkam

import android.content.Intent
import android.widget.Toast
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.lazy.itemsIndexed
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Search
import androidx.compose.material.icons.filled.Settings
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.Card
import androidx.compose.material3.CardDefaults
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.LinearProgressIndicator
import androidx.compose.material3.OutlinedButton
import androidx.compose.material3.Switch
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import java.util.Calendar

@Composable
fun HomeScreen(
    levels: List<Level>,
    stars: Map<String, Int>,
    speaker: Speaker,
    onLevel: (Level) -> Unit,
    onSettings: () -> Unit,
    onFamily: () -> Unit,
    onSearch: () -> Unit
) {
    val family = remember { Cast.all.filter { it.main } }
    val daily = remember(levels) {
        val pool = levels.flatMap { l -> l.lessons.flatMap { it.items } }
            .filter { it.en.contains(' ') && it.ml.isNotBlank() && it.en.length <= 50 }
        if (pool.isEmpty()) null
        else pool[Calendar.getInstance().get(Calendar.DAY_OF_YEAR) % pool.size]
    }

    Column(Modifier.fillMaxSize()) {
        TopBar("ഇംഗ്ലീഷ് പഠിക്കാം", "Learn English with Malayalam", Primary, onBack = null) {
            IconButton(onClick = onSearch) {
                Icon(Icons.Filled.Search, contentDescription = "Search", tint = Color.White)
            }
            IconButton(onClick = onSettings) {
                Icon(Icons.Filled.Settings, contentDescription = "Settings", tint = Color.White)
            }
        }
        LazyColumn(
            contentPadding = PaddingValues(16.dp),
            verticalArrangement = Arrangement.spacedBy(14.dp)
        ) {
            if (daily != null) {
                item {
                    Card(
                        Modifier.fillMaxWidth(),
                        shape = RoundedCornerShape(20.dp),
                        colors = CardDefaults.cardColors(containerColor = Color(0xFFFFF3E0))
                    ) {
                        Column(Modifier.padding(18.dp)) {
                            Text("☀️ ഇന്നത്തെ വാക്യം", fontWeight = FontWeight.Bold, color = Color(0xFFE65100))
                            Spacer(Modifier.height(6.dp))
                            Text(daily.en, fontSize = 22.sp, fontWeight = FontWeight.SemiBold)
                            Text(daily.ml, fontSize = 17.sp, color = Color.DarkGray, lineHeight = 26.sp)
                            Spacer(Modifier.height(8.dp))
                            Button(
                                onClick = { speaker.speak(daily.en) },
                                colors = ButtonDefaults.buttonColors(containerColor = Color(0xFFFF9800))
                            ) { Text("🔊 കേൾക്കാം") }
                        }
                    }
                }
            }
            if (family.isNotEmpty()) {
                item {
                    Card(
                        Modifier
                            .fillMaxWidth()
                            .clip(RoundedCornerShape(20.dp))
                            .clickable { onFamily() },
                        shape = RoundedCornerShape(20.dp),
                        colors = CardDefaults.cardColors(containerColor = Color(0xFFE8F5E9))
                    ) {
                        Column(Modifier.padding(18.dp)) {
                            Text("🏡 നമ്മുടെ കുടുംബം", fontWeight = FontWeight.Bold, fontSize = 20.sp, color = Color(0xFF2E7D32))
                            Text("Meet the Family – പാഠങ്ങളിലെ കഥാപാത്രങ്ങൾ", fontSize = 14.sp, color = Color.DarkGray)
                            Spacer(Modifier.height(10.dp))
                            Row(horizontalArrangement = Arrangement.spacedBy(12.dp)) {
                                family.forEach { c ->
                                    Column(horizontalAlignment = Alignment.CenterHorizontally) {
                                        Text(c.emoji, fontSize = 36.sp)
                                        Text(c.aliases.firstOrNull() ?: c.name, fontSize = 13.sp, fontWeight = FontWeight.SemiBold)
                                    }
                                }
                            }
                        }
                    }
                }
            }
            levels.forEachIndexed { idx, level ->
                if (level.group.isNotBlank() && (idx == 0 || levels[idx - 1].group != level.group)) {
                    item {
                        Text(
                            level.group,
                            Modifier.padding(top = 10.dp, start = 4.dp),
                            fontSize = 19.sp,
                            fontWeight = FontWeight.Bold,
                            color = Color(0xFF37474F)
                        )
                    }
                }
                item { LevelCard(level, stars, onLevel) }
            }
            item {
                Text(
                    "Trinity Technologies, Thiruvananthapuram",
                    Modifier.fillMaxWidth(),
                    textAlign = TextAlign.Center,
                    color = Color.Gray,
                    fontSize = 12.sp
                )
            }
        }
    }
}

@Composable
fun FamilyScreen(speaker: Speaker, onBack: () -> Unit) {
    val family = remember { Cast.all.filter { it.main } }
    Column(Modifier.fillMaxSize()) {
        TopBar("നമ്മുടെ കുടുംബം", "Meet the Family", Color(0xFF2E7D32), onBack)
        LazyColumn(
            contentPadding = PaddingValues(16.dp),
            verticalArrangement = Arrangement.spacedBy(12.dp)
        ) {
            items(family) { c ->
                Card(
                    Modifier.fillMaxWidth(),
                    shape = RoundedCornerShape(20.dp),
                    colors = CardDefaults.cardColors(containerColor = Color.White),
                    elevation = CardDefaults.cardElevation(3.dp)
                ) {
                    Column(Modifier.padding(18.dp)) {
                        Row(verticalAlignment = Alignment.CenterVertically) {
                            Text(c.emoji, fontSize = 52.sp)
                            Column(Modifier.padding(start = 14.dp)) {
                                val nick = c.aliases.firstOrNull()
                                Text(
                                    if (nick != null) "${c.name} ($nick)" else c.name,
                                    fontSize = 22.sp,
                                    fontWeight = FontWeight.Bold,
                                    color = Color(0xFF2E7D32)
                                )
                                Text(c.nameMl, fontSize = 16.sp)
                                Text("${c.role} – ${c.roleMl}", fontSize = 14.sp, color = Color.Gray)
                            }
                        }
                        Spacer(Modifier.height(10.dp))
                        Text(c.bio, fontSize = 18.sp, lineHeight = 26.sp, fontWeight = FontWeight.Medium)
                        Spacer(Modifier.height(4.dp))
                        Text(c.bioMl, fontSize = 16.sp, lineHeight = 24.sp, color = Color.DarkGray)
                        Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                            Button(onClick = { speaker.speak(c.bio, pitch = c.pitch) }) { Text("🔊 കേൾക്കാം") }
                            OutlinedButton(onClick = { speaker.speak(c.bio, slow = true, pitch = c.pitch) }) { Text("🐢 പതുക്കെ") }
                        }
                    }
                }
            }
        }
    }
}

@Composable
private fun LevelCard(level: Level, stars: Map<String, Int>, onLevel: (Level) -> Unit) {
    val done = level.lessons.count { (stars[it.id] ?: 0) > 0 }
    val total = level.lessons.size.coerceAtLeast(1)
    Card(
        Modifier
            .fillMaxWidth()
            .clip(RoundedCornerShape(20.dp))
            .clickable { onLevel(level) },
        shape = RoundedCornerShape(20.dp),
        colors = CardDefaults.cardColors(containerColor = level.color)
    ) {
        Column(Modifier.padding(20.dp)) {
            Text(level.title, color = Color.White.copy(alpha = 0.9f), fontSize = 14.sp, fontWeight = FontWeight.Bold)
            Text(level.titleMl, color = Color.White, fontSize = 24.sp, fontWeight = FontWeight.Bold)
            Text(level.subtitle, color = Color.White, fontSize = 15.sp, lineHeight = 22.sp)
            Spacer(Modifier.height(12.dp))
            LinearProgressIndicator(
                progress = { done.toFloat() / total },
                modifier = Modifier
                    .fillMaxWidth()
                    .height(8.dp)
                    .clip(RoundedCornerShape(4.dp)),
                color = Color.White,
                trackColor = Color.White.copy(alpha = 0.3f)
            )
            Spacer(Modifier.height(6.dp))
            Text("$done / ${level.lessons.size} പാഠങ്ങൾ പൂർത്തിയായി", color = Color.White, fontSize = 13.sp)
        }
    }
}

fun typeLabel(type: String) = when (type) {
    "conversation" -> "💬 സംഭാഷണം"
    "grammar" -> "📘 ഗ്രാമർ"
    else -> "🃏 പഠന കാർഡുകൾ"
}

fun starText(n: Int) = "★".repeat(n) + "☆".repeat(3 - n.coerceIn(0, 3))

@Composable
fun LevelScreen(level: Level, stars: Map<String, Int>, onLesson: (Lesson) -> Unit, onBack: () -> Unit) {
    Column(Modifier.fillMaxSize()) {
        TopBar(level.titleMl, level.title, level.color, onBack)
        LazyColumn(
            contentPadding = PaddingValues(16.dp),
            verticalArrangement = Arrangement.spacedBy(10.dp)
        ) {
            itemsIndexed(level.lessons) { i, lesson ->
                val s = stars[lesson.id] ?: 0
                Card(
                    Modifier
                        .fillMaxWidth()
                        .clip(RoundedCornerShape(16.dp))
                        .clickable { onLesson(lesson) },
                    shape = RoundedCornerShape(16.dp),
                    colors = CardDefaults.cardColors(containerColor = Color.White),
                    elevation = CardDefaults.cardElevation(2.dp)
                ) {
                    Row(Modifier.padding(14.dp), verticalAlignment = Alignment.CenterVertically) {
                        Box(
                            Modifier
                                .size(56.dp)
                                .clip(CircleShape)
                                .background(level.color.copy(alpha = 0.15f)),
                            contentAlignment = Alignment.Center
                        ) { Text(lesson.emoji.ifBlank { "${i + 1}" }, fontSize = 28.sp) }
                        Column(
                            Modifier
                                .weight(1f)
                                .padding(start = 14.dp)
                        ) {
                            Text("${i + 1}. ${lesson.titleMl}", fontSize = 18.sp, fontWeight = FontWeight.Bold)
                            Text(lesson.title, fontSize = 14.sp, color = Color.Gray)
                            Text(typeLabel(lesson.type), fontSize = 12.sp, color = level.color)
                        }
                        Text(starText(s), color = Color(0xFFFFB300), fontSize = 18.sp)
                    }
                }
            }
        }
    }
}

@Composable
fun <T> ChoiceRow(options: List<Pair<String, T>>, selected: T, onSelect: (T) -> Unit) {
    Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
        options.forEach { (label, value) ->
            if (value == selected) {
                Button(
                    onClick = { onSelect(value) },
                    modifier = Modifier.weight(1f),
                    contentPadding = PaddingValues(4.dp)
                ) { Text(label, textAlign = TextAlign.Center, fontSize = 14.sp) }
            } else {
                OutlinedButton(
                    onClick = { onSelect(value) },
                    modifier = Modifier.weight(1f),
                    contentPadding = PaddingValues(4.dp)
                ) { Text(label, textAlign = TextAlign.Center, fontSize = 14.sp) }
            }
        }
    }
}

@Composable
private fun SettingTitle(text: String) {
    Text(text, fontWeight = FontWeight.Bold, fontSize = 16.sp)
}

@Composable
private fun SwitchRow(label: String, checked: Boolean, onChange: (Boolean) -> Unit) {
    Row(Modifier.fillMaxWidth(), verticalAlignment = Alignment.CenterVertically) {
        Text(label, Modifier.weight(1f), fontSize = 16.sp)
        Switch(checked = checked, onCheckedChange = onChange)
    }
}

@Composable
fun SettingsScreen(settings: AppSettings, speaker: Speaker, onChange: (AppSettings) -> Unit, onBack: () -> Unit) {
    val ctx = LocalContext.current
    Column(Modifier.fillMaxSize()) {
        TopBar("ക്രമീകരണങ്ങൾ", "Settings", Primary, onBack)
        Column(
            Modifier
                .verticalScroll(rememberScrollState())
                .padding(16.dp),
            verticalArrangement = Arrangement.spacedBy(14.dp)
        ) {
            SettingTitle("സംസാര വേഗത (Speech speed)")
            ChoiceRow(
                listOf("പതുക്കെ" to 0.6f, "സാധാരണ" to 0.85f, "വേഗം" to 1.05f),
                settings.rate
            ) { onChange(settings.copy(rate = it)) }

            SettingTitle("അക്ഷര വലിപ്പം (Text size)")
            ChoiceRow(
                listOf("ചെറുത്" to 0.9f, "സാധാരണ" to 1.0f, "വലുത്" to 1.2f, "വളരെ വലുത്" to 1.4f),
                settings.textScale
            ) { onChange(settings.copy(textScale = it)) }

            SettingTitle("ഉച്ചാരണ ശൈലി (Accent)")
            ChoiceRow(
                listOf("ഇന്ത്യൻ" to true, "അമേരിക്കൻ" to false),
                settings.indianAccent
            ) { onChange(settings.copy(indianAccent = it)) }

            SwitchRow("ഉച്ചാരണം മലയാളത്തിൽ കാണിക്കുക", settings.showPron) {
                onChange(settings.copy(showPron = it))
            }
            SwitchRow("കാർഡ് തുറക്കുമ്പോൾ തനിയെ വായിക്കുക", settings.autoPlay) {
                onChange(settings.copy(autoPlay = it))
            }

            Button(
                onClick = { speaker.speak("Hello! Welcome. Let us learn English together.") },
                modifier = Modifier.fillMaxWidth()
            ) { Text("🔊 ശബ്ദം പരിശോധിക്കുക") }

            OutlinedButton(
                onClick = {
                    try {
                        ctx.startActivity(
                            Intent("com.android.settings.TTS_SETTINGS").addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)
                        )
                    } catch (e: Exception) {
                        Toast.makeText(ctx, "ഫോണിന്റെ Settings → Text-to-speech തുറക്കുക", Toast.LENGTH_LONG).show()
                    }
                },
                modifier = Modifier.fillMaxWidth()
            ) { Text("⚙️ ഫോണിലെ Text-to-Speech ക്രമീകരണം") }

            Text(
                "ശബ്ദം കേൾക്കുന്നില്ലെങ്കിൽ Play Store-ൽ നിന്ന് 'Speech Services by Google' ഇൻസ്റ്റാൾ / അപ്ഡേറ്റ് ചെയ്യുക. " +
                    "🎤 (പറഞ്ഞു നോക്കൂ) പ്രവർത്തിക്കാൻ ഫോണിൽ Google ആപ്പ് ഉണ്ടായിരിക്കണം.",
                fontSize = 14.sp,
                color = Color.Gray,
                lineHeight = 22.sp
            )

            Card(
                Modifier.fillMaxWidth(),
                colors = CardDefaults.cardColors(containerColor = Color(0xFFE3F2FD))
            ) {
                Column(Modifier.padding(16.dp)) {
                    Text("Trinity Technologies", fontWeight = FontWeight.Bold, fontSize = 17.sp)
                    Text("Thiruvananthapuram, Kerala")
                    Text("📞 9447387064, 9847003556")
                    Text("🌐 www.trinitytechnology.in")
                }
            }
        }
    }
}
