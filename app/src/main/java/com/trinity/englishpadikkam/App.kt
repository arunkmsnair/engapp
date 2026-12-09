package com.trinity.englishpadikkam

import androidx.activity.compose.BackHandler
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.RowScope
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.filled.ArrowBack
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.material3.lightColorScheme
import androidx.compose.runtime.Composable
import androidx.compose.runtime.CompositionLocalProvider
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.key
import androidx.compose.runtime.mutableStateListOf
import androidx.compose.runtime.mutableStateMapOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.Density
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp

val Primary = Color(0xFF1565C0)
val AppBg = Color(0xFFFFFBF2)

private val AppColors = lightColorScheme(
    primary = Primary,
    secondary = Color(0xFFFF9800),
    background = AppBg,
    surface = Color.White
)

sealed class Screen {
    data object Home : Screen()
    data object Settings : Screen()
    data object Family : Screen()
    data object Search : Screen()
    data class LevelS(val level: Level) : Screen()
    data class LessonS(val level: Level, val lesson: Lesson) : Screen()
    data class QuizS(val level: Level, val lesson: Lesson) : Screen()
    data class SpeakS(val level: Level, val lesson: Lesson) : Screen()
    data class RoleS(val level: Level, val lesson: Lesson) : Screen()
}

@Composable
fun App(levels: List<Level>, speaker: Speaker, store: Store) {
    val stack = remember { mutableStateListOf<Screen>(Screen.Home) }
    var settings by remember { mutableStateOf(store.loadSettings()) }
    val stars = remember {
        mutableStateMapOf<String, Int>().apply {
            levels.flatMap { it.lessons }.forEach { put(it.id, store.stars(it.id)) }
        }
    }

    LaunchedEffect(settings) {
        speaker.rate = settings.rate
        speaker.setIndian(settings.indianAccent)
    }

    fun push(s: Screen) {
        speaker.stop()
        stack.add(s)
    }

    fun pop() {
        speaker.stop()
        if (stack.size > 1) stack.removeAt(stack.lastIndex)
    }

    BackHandler(enabled = stack.size > 1) { pop() }

    val density = LocalDensity.current
    MaterialTheme(colorScheme = AppColors) {
        CompositionLocalProvider(
            LocalDensity provides Density(density.density, density.fontScale * settings.textScale)
        ) {
            Surface(Modifier.fillMaxSize(), color = AppBg) {
                val current = stack.last()
                key(current) {
                    when (current) {
                        Screen.Home -> HomeScreen(
                            levels = levels,
                            stars = stars,
                            speaker = speaker,
                            onLevel = { push(Screen.LevelS(it)) },
                            onSettings = { push(Screen.Settings) },
                            onFamily = { push(Screen.Family) },
                            onSearch = { push(Screen.Search) }
                        )

                        Screen.Search -> SearchScreen(
                            levels = levels,
                            speaker = speaker,
                            onOpen = { lv, ls -> push(Screen.LessonS(lv, ls)) },
                            onBack = { pop() }
                        )

                        is Screen.SpeakS -> SpeakChallengeScreen(
                            level = current.level,
                            lesson = current.lesson,
                            speaker = speaker,
                            onBack = { pop() }
                        )

                        is Screen.RoleS -> RolePlayScreen(
                            level = current.level,
                            lesson = current.lesson,
                            speaker = speaker,
                            onBack = { pop() }
                        )

                        Screen.Family -> FamilyScreen(speaker = speaker, onBack = { pop() })

                        Screen.Settings -> SettingsScreen(
                            settings = settings,
                            speaker = speaker,
                            onChange = {
                                settings = it
                                store.saveSettings(it)
                            },
                            onBack = { pop() }
                        )

                        is Screen.LevelS -> LevelScreen(
                            level = current.level,
                            stars = stars,
                            onLesson = { push(Screen.LessonS(current.level, it)) },
                            onBack = { pop() }
                        )

                        is Screen.LessonS -> LessonScreen(
                            level = current.level,
                            lesson = current.lesson,
                            settings = settings,
                            speaker = speaker,
                            onQuiz = { push(Screen.QuizS(current.level, current.lesson)) },
                            onSpeak = { push(Screen.SpeakS(current.level, current.lesson)) },
                            onRole = { push(Screen.RoleS(current.level, current.lesson)) },
                            onBack = { pop() }
                        )

                        is Screen.QuizS -> {
                            val idx = current.level.lessons.indexOf(current.lesson)
                            val next = current.level.lessons.getOrNull(idx + 1)
                            QuizScreen(
                                level = current.level,
                                lesson = current.lesson,
                                speaker = speaker,
                                hasNext = next != null,
                                onFinish = { s ->
                                    store.saveStars(current.lesson.id, s)
                                    stars[current.lesson.id] = store.stars(current.lesson.id)
                                },
                                onBack = { pop() },
                                onNext = {
                                    speaker.stop()
                                    // remove quiz + lesson, then open the next lesson
                                    stack.removeAt(stack.lastIndex)
                                    stack.removeAt(stack.lastIndex)
                                    if (next != null) stack.add(Screen.LessonS(current.level, next))
                                }
                            )
                        }
                    }
                }
            }
        }
    }
}

@Composable
fun TopBar(
    title: String,
    subtitle: String?,
    color: Color,
    onBack: (() -> Unit)?,
    actions: @Composable RowScope.() -> Unit = {}
) {
    Row(
        Modifier
            .fillMaxWidth()
            .background(color)
            .padding(horizontal = 8.dp, vertical = 10.dp),
        verticalAlignment = Alignment.CenterVertically
    ) {
        if (onBack != null) {
            IconButton(onClick = onBack) {
                Icon(Icons.AutoMirrored.Filled.ArrowBack, contentDescription = "Back", tint = Color.White)
            }
        }
        Column(
            Modifier
                .weight(1f)
                .padding(start = 8.dp)
        ) {
            Text(
                title,
                color = Color.White,
                fontSize = 20.sp,
                fontWeight = FontWeight.Bold,
                maxLines = 1,
                overflow = TextOverflow.Ellipsis
            )
            if (!subtitle.isNullOrBlank()) {
                Text(
                    subtitle,
                    color = Color.White.copy(alpha = 0.85f),
                    fontSize = 13.sp,
                    maxLines = 1,
                    overflow = TextOverflow.Ellipsis
                )
            }
        }
        actions()
    }
}
