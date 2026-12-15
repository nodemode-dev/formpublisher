package ai.nodemode.formpublisher

import android.app.Application

class FormpublisherApp : Application() {
    val engine: Engine by lazy { Engine(this) }
}
