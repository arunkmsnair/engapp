package com.trinity.englishpadikkam

import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.Card
import androidx.compose.material3.CardDefaults
import androidx.compose.material3.LinearProgressIndicator
import androidx.compose.material3.OutlinedButton
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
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

private val Good = Color(0xFF2E7D32)
private val Bad = Color(0xFFC62828)

@Composable
fun QuizScreen(
    level: Level,
    lesson: Lesson,
    speaker: Speaker,
    hasNext: Boolean,
    onFinish: (Int) -> Unit,
    onBack: () -> Unit,
    onNext: () -> Unit
) {
    var round by remember { mutableIntStateOf(0) }
    val questions = remember(round) { buildQuiz(lesson, level) }
    var qi by remember(round) { mutableIntStateOf(0) }
    var selected by remember(round) { mutableStateOf<String?>(null) }
    var score by remember(round) { mutableIntStateOf(0) }
    var done by remember(round) { mutableStateOf(false) }

    Column(Modifier.fillMaxSize()) {
        TopBar("ക്വിസ്: ${lesson.titleMl}", lesson.title, level.color, onBack)

        if (questions.isEmpty()) {
            Text("ഈ പാഠത്തിന് ക്വിസ് ഇല്ല.", Modifier.padding(24.dp))
        } else if (done) {
            val stars = starsFor(score, questions.size)
            LaunchedEffect(round) { onFinish(stars) }
            Column(
                Modifier
                    .fillMaxSize()
                    .verticalScroll(rememberScrollState())
                    .padding(24.dp),
                horizontalAlignment = Alignment.CenterHorizontally,
                verticalArrangement = Arrangement.spacedBy(14.dp)
            ) {
                Spacer(Modifier.height(20.dp))
                Text("⭐".repeat(stars).ifEmpty { "🙂" }, fontSize = 56.sp)
                Text("$score / ${questions.size} ശരി", fontSize = 28.sp, fontWeight = FontWeight.Bold)
                val msg = when (stars) {
                    3 -> "അതിഗംഭീരം! 🎉"
                    2 -> "വളരെ നല്ലത്! 👏"
                    1 -> "നല്ല തുടക്കം! ഒന്നുകൂടി ശ്രമിച്ചാൽ ഇനിയും മെച്ചപ്പെടും 💪"
                    else -> "സാരമില്ല! പാഠം ഒന്നുകൂടി നോക്കിയിട്ട് ശ്രമിക്കൂ 🙂"
                }
                Text(msg, fontSize = 20.sp, textAlign = TextAlign.Center, lineHeight = 30.sp)
                Spacer(Modifier.height(10.dp))
                Button(
                    onClick = { round++ },
                    modifier = Modifier
                        .fillMaxWidth()
                        .height(56.dp),
                    colors = ButtonDefaults.buttonColors(containerColor = level.color)
                ) { Text("🔁 വീണ്ടും ക്വിസ്", fontSize = 17.sp) }
                OutlinedButton(
                    onClick = onBack,
                    modifier = Modifier
                        .fillMaxWidth()
                        .height(56.dp)
                ) { Text("📚 പാഠത്തിലേക്ക് മടങ്ങാം", fontSize = 17.sp) }
                Button(
                    onClick = onNext,
                    modifier = Modifier
                        .fillMaxWidth()
                        .height(56.dp),
                    colors = ButtonDefaults.buttonColors(containerColor = Color(0xFFFF9800))
                ) { Text(if (hasNext) "അടുത്ത പാഠം ▶" else "ലെവലിലേക്ക് ▶", fontSize = 17.sp) }
            }
        } else {
            val q = questions[qi]
            LaunchedEffect(round, qi) {
                if (q.promptIsEnglish) speaker.speak(q.speakText)
            }
            LinearProgressIndicator(
                progress = { (qi + 1f) / questions.size },
                modifier = Modifier.fillMaxWidth(),
                color = level.color
            )
            Column(
                Modifier
                    .weight(1f)
                    .verticalScroll(rememberScrollState())
                    .padding(16.dp),
                verticalArrangement = Arrangement.spacedBy(12.dp)
            ) {
                Text(
                    "ചോദ്യം ${qi + 1} / ${questions.size}",
                    color = Color.Gray,
                    modifier = Modifier.fillMaxWidth(),
                    textAlign = TextAlign.Center
                )
                Text(
                    if (q.promptIsEnglish) "ഇതിന്റെ അർത്ഥം എന്താണ്?" else "ഇത് ഇംഗ്ലീഷിൽ എങ്ങനെ പറയും?",
                    fontSize = 17.sp,
                    modifier = Modifier.fillMaxWidth(),
                    textAlign = TextAlign.Center
                )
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
                        if (q.emoji.isNotBlank()) Text(q.emoji, fontSize = 48.sp)
                        Text(
                            q.prompt,
                            fontSize = if (q.prompt.length < 20) 30.sp else 22.sp,
                            fontWeight = FontWeight.Bold,
                            textAlign = TextAlign.Center,
                            lineHeight = 34.sp
                        )
                        if (q.promptIsEnglish) {
                            TextButton(onClick = { speaker.speak(q.speakText) }) { Text("🔊 വീണ്ടും കേൾക്കാം") }
                        }
                    }
                }
                q.options.forEach { opt ->
                    val sel = selected
                    val bg = when {
                        sel == null -> Color.White
                        opt == q.answer -> Good.copy(alpha = 0.18f)
                        opt == sel -> Bad.copy(alpha = 0.18f)
                        else -> Color.White
                    }
                    Card(
                        Modifier
                            .fillMaxWidth()
                            .clip(RoundedCornerShape(16.dp))
                            .clickable(enabled = sel == null) {
                                selected = opt
                                if (opt == q.answer) score++
                                speaker.speak(q.speakText)
                            },
                        shape = RoundedCornerShape(16.dp),
                        colors = CardDefaults.cardColors(containerColor = bg),
                        elevation = CardDefaults.cardElevation(2.dp)
                    ) {
                        Text(opt, Modifier.padding(18.dp), fontSize = 19.sp, lineHeight = 28.sp)
                    }
                }
                val sel = selected
                if (sel != null) {
                    val correct = sel == q.answer
                    Text(
                        if (correct) "✅ ശരിയാണ്! മിടുക്ക്!" else "❌ ശരിയുത്തരം: ${q.answer}",
                        color = if (correct) Good else Bad,
                        fontWeight = FontWeight.Bold,
                        fontSize = 18.sp,
                        lineHeight = 26.sp
                    )
                    Button(
                        onClick = {
                            if (qi < questions.size - 1) {
                                qi++
                                selected = null
                            } else {
                                done = true
                            }
                        },
                        modifier = Modifier
                            .fillMaxWidth()
                            .height(56.dp),
                        colors = ButtonDefaults.buttonColors(containerColor = level.color)
                    ) { Text(if (qi < questions.size - 1) "അടുത്ത ചോദ്യം ▶" else "ഫലം കാണാം", fontSize = 17.sp) }
                }
            }
        }
    }
}
