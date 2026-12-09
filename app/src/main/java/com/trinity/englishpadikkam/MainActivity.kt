package com.trinity.englishpadikkam

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent

class MainActivity : ComponentActivity() {
    private lateinit var speaker: Speaker

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        speaker = Speaker(this)
        val levels = ContentRepo.load(this)
        val store = Store(this)
        setContent { App(levels, speaker, store) }
    }

    override fun onDestroy() {
        speaker.shutdown()
        super.onDestroy()
    }
}
