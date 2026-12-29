package ai.nodemode.formpublisher

import android.content.ContentResolver
import android.content.Context
import android.net.Uri
import android.provider.OpenableColumns
import android.webkit.CookieManager
import java.io.File
import java.io.FileInputStream
import java.io.FileOutputStream
import java.io.InputStream
import java.io.OutputStream
import java.net.HttpURLConnection
import java.net.URL

object Files {
    private const val NAME_MAX = 120
    private const val SIZE_MAX = 600L shl 20
    private val unsafe = Regex("[^A-Za-z0-9 ._()-]")
    private val known = listOf(".zip", ".fweb", ".fpub")
    private val byType = mapOf(
        "application/zip" to ".zip",
        "application/x-zip-compressed" to ".zip",
        "application/x-formweb" to ".fweb",
        "application/x-formpublisher-package" to ".fpub",
    )

    fun home(context: Context): File = context.filesDir.canonicalFile

    fun data(context: Context): File = File(home(context), "FormPublisher").canonicalFile

    private fun shared(context: Context): File = File(data(context), "shared").apply { mkdirs() }

    fun displayName(context: Context, uri: Uri): String? = runCatching {
        context.contentResolver.query(uri, arrayOf(OpenableColumns.DISPLAY_NAME), null, null, null)?.use { cursor ->
            if (cursor.moveToFirst()) cursor.getString(0) else null
        }
    }.getOrNull() ?: uri.lastPathSegment?.substringAfterLast('/')

    private fun copyCapped(input: InputStream, out: OutputStream): Boolean {
        val buffer = ByteArray(64 * 1024)
        var total = 0L
        while (true) {
            val n = input.read(buffer)
            if (n < 0) return true
            total += n
            if (total > SIZE_MAX) return false
            out.write(buffer, 0, n)
        }
    }

    private fun unique(folder: File, name: String): File {
        val stem = name.substringBeforeLast('.')
        val ext = name.substringAfterLast('.', "")
        var target = File(folder, name)
        var n = 2
        while (target.exists()) target = File(folder, if (ext.isEmpty()) "$stem ($n)" else "$stem ($n).$ext").also { n++ }
        return target
    }

    fun bringIn(context: Context, uri: Uri): File? = runCatching {
        if (uri.scheme != ContentResolver.SCHEME_CONTENT) return null
        val given = displayName(context, uri)?.let { unsafe.replace(it, "_").trim('.', ' ') }.orEmpty().take(NAME_MAX)
        val type = context.contentResolver.getType(uri)?.lowercase()
        val ending = known.firstOrNull { given.lowercase().endsWith(it) } ?: byType[type] ?: return null
        val name = if (given.lowercase().endsWith(ending)) given else (given.ifEmpty { "Site" } + ending)
        val target = unique(shared(context), name)
        val kept = try {
            context.contentResolver.openInputStream(uri)?.use { input -> FileOutputStream(target).use { copyCapped(input, it) } } == true
        } catch (e: Exception) {
            false
        }
        if (!kept) {
            target.delete()
            return null
        }
        target
    }.getOrNull()

    fun fetch(context: Context, url: String, name: String): File? = runCatching {
        val safe = unsafe.replace(name, "_").trim('.', ' ').take(NAME_MAX).ifEmpty { "download" }
        val folder = File(context.cacheDir, "outgoing").apply { mkdirs() }
        val target = File(folder, safe)
        val connection = URL(url).openConnection() as HttpURLConnection
        try {
            connection.connectTimeout = 10_000
            connection.readTimeout = 120_000
            CookieManager.getInstance().getCookie(url)?.let { connection.setRequestProperty("Cookie", it) }
            if (connection.responseCode != 200) return null
            val kept = connection.inputStream.use { input -> FileOutputStream(target).use { copyCapped(input, it) } }
            if (!kept) {
                target.delete()
                return null
            }
        } finally {
            connection.disconnect()
        }
        target
    }.getOrNull()

    fun copyOut(context: Context, file: File, uri: Uri): Boolean = runCatching {
        context.contentResolver.openOutputStream(uri, "wt")?.use { out -> FileInputStream(file).use { it.copyTo(out) } } != null
    }.getOrDefault(false)
}
