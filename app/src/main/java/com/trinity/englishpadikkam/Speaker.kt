package com.trinity.englishpadikkam

import android.content.Context
import android.os.Handler
import android.os.Looper
import android.speech.tts.TextToSpeech
import android.speech.tts.UtteranceProgressListener
import java.util.Locale

/** Wraps Android Text-to-Speech. Works offline once the phone has an English voice. */
class Speaker(context: Context) : TextToSpeech.OnInitListener {
    private val main = Handler(Looper.getMainLooper())
    private val tts = TextToSpeech(context.applicationContext, this)
    private var ready = false
    private var indian = true
    private var lastLine = -1

    var rate = 0.85f

    /** Called with the index of the conversation line being spoken, or -1 when stopped. */
    var onLine: ((Int) -> Unit)? = null

    override fun onInit(status: Int) {
        if (status != TextToSpeech.SUCCESS) return
        applyLanguage()
        tts.setOnUtteranceProgressListener(object : UtteranceProgressListener() {
            override fun onStart(utteranceId: String?) {
                val i = lineIndex(utteranceId) ?: return
                main.post { onLine?.invoke(i) }
            }

            override fun onDone(utteranceId: String?) {
                val i = lineIndex(utteranceId) ?: return
                if (i == lastLine) main.post { onLine?.invoke(-1) }
            }

            @Deprecated("Deprecated in Java")
            override fun onError(utteranceId: String?) {
                main.post { onLine?.invoke(-1) }
            }
        })
        ready = true
    }

    private fun lineIndex(id: String?): Int? =
        id?.takeIf { it.startsWith("line_") }?.removePrefix("line_")?.toIntOrNull()

    private fun applyLanguage() {
        val r = tts.setLanguage(if (indian) Locale("en", "IN") else Locale.US)
        if (r == TextToSpeech.LANG_MISSING_DATA || r == TextToSpeech.LANG_NOT_SUPPORTED) {
            tts.setLanguage(Locale.US)
        }
    }

    fun setIndian(value: Boolean) {
        if (value == indian) return
        indian = value
        if (ready) applyLanguage()
    }

    fun speak(text: String, slow: Boolean = false, pitch: Float = 1.0f) {
        onLine?.invoke(-1)
        if (!ready) return
        tts.setPitch(pitch)
        tts.setSpeechRate(if (slow) rate * 0.65f else rate)
        tts.speak(text, TextToSpeech.QUEUE_FLUSH, null, "single")
    }

    /** Reads a whole conversation; the two speakers get different voice pitch. */
    fun playConversation(lines: List<Item>, firstSpeaker: String) {
        if (!ready || lines.isEmpty()) return
        lastLine = lines.lastIndex
        tts.setSpeechRate(rate)
        lines.forEachIndexed { i, line ->
            val pitch = Cast.find(line.speaker)?.pitch
                ?: if (line.speaker == firstSpeaker) 0.9f else 1.25f
            tts.setPitch(pitch)
            val mode = if (i == 0) TextToSpeech.QUEUE_FLUSH else TextToSpeech.QUEUE_ADD
            tts.speak(line.en, mode, null, "line_$i")
        }
        tts.setPitch(1.0f)
    }

    fun stop() {
        if (ready) tts.stop()
        onLine?.invoke(-1)
    }

    fun shutdown() {
        tts.stop()
        tts.shutdown()
    }
}
