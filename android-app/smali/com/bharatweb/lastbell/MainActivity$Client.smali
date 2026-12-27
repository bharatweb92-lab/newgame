.class public Lcom/bharatweb/lastbell/MainActivity$Client;
.super Landroid/webkit/WebViewClient;
.source "MainActivity.java"

.field private final activity:Lcom/bharatweb/lastbell/MainActivity;

.method public constructor <init>(Lcom/bharatweb/lastbell/MainActivity;)V
    .registers 3
    invoke-direct {p0}, Landroid/webkit/WebViewClient;-><init>()V
    iput-object p1, p0, Lcom/bharatweb/lastbell/MainActivity$Client;->activity:Lcom/bharatweb/lastbell/MainActivity;
    return-void
.end method

.method private static mimeFor(Ljava/lang/String;)Ljava/lang/String;
    .registers 3
    const-string v1, ".html"
    invoke-virtual {p0, v1}, Ljava/lang/String;->endsWith(Ljava/lang/String;)Z
    move-result v0
    if-nez v0, :html
    const-string v1, ".htm"
    invoke-virtual {p0, v1}, Ljava/lang/String;->endsWith(Ljava/lang/String;)Z
    move-result v0
    if-nez v0, :html
    const-string v1, ".js"
    invoke-virtual {p0, v1}, Ljava/lang/String;->endsWith(Ljava/lang/String;)Z
    move-result v0
    if-nez v0, :js
    const-string v1, ".mjs"
    invoke-virtual {p0, v1}, Ljava/lang/String;->endsWith(Ljava/lang/String;)Z
    move-result v0
    if-nez v0, :js
    const-string v1, ".css"
    invoke-virtual {p0, v1}, Ljava/lang/String;->endsWith(Ljava/lang/String;)Z
    move-result v0
    if-nez v0, :css
    const-string v1, ".json"
    invoke-virtual {p0, v1}, Ljava/lang/String;->endsWith(Ljava/lang/String;)Z
    move-result v0
    if-nez v0, :json
    const-string v1, ".glb"
    invoke-virtual {p0, v1}, Ljava/lang/String;->endsWith(Ljava/lang/String;)Z
    move-result v0
    if-nez v0, :glb
    const-string v1, ".gltf"
    invoke-virtual {p0, v1}, Ljava/lang/String;->endsWith(Ljava/lang/String;)Z
    move-result v0
    if-nez v0, :gltf
    const-string v1, ".mp3"
    invoke-virtual {p0, v1}, Ljava/lang/String;->endsWith(Ljava/lang/String;)Z
    move-result v0
    if-nez v0, :mp3
    const-string v1, ".webp"
    invoke-virtual {p0, v1}, Ljava/lang/String;->endsWith(Ljava/lang/String;)Z
    move-result v0
    if-nez v0, :webp
    const-string v1, ".png"
    invoke-virtual {p0, v1}, Ljava/lang/String;->endsWith(Ljava/lang/String;)Z
    move-result v0
    if-nez v0, :png
    const-string v1, ".jpg"
    invoke-virtual {p0, v1}, Ljava/lang/String;->endsWith(Ljava/lang/String;)Z
    move-result v0
    if-nez v0, :jpg
    const-string v1, ".jpeg"
    invoke-virtual {p0, v1}, Ljava/lang/String;->endsWith(Ljava/lang/String;)Z
    move-result v0
    if-nez v0, :jpg
    const-string v1, ".svg"
    invoke-virtual {p0, v1}, Ljava/lang/String;->endsWith(Ljava/lang/String;)Z
    move-result v0
    if-nez v0, :svg
    const-string v1, ".txt"
    invoke-virtual {p0, v1}, Ljava/lang/String;->endsWith(Ljava/lang/String;)Z
    move-result v0
    if-nez v0, :txt
    const-string v1, ".wasm"
    invoke-virtual {p0, v1}, Ljava/lang/String;->endsWith(Ljava/lang/String;)Z
    move-result v0
    if-nez v0, :wasm
    const-string v1, ".ico"
    invoke-virtual {p0, v1}, Ljava/lang/String;->endsWith(Ljava/lang/String;)Z
    move-result v0
    if-nez v0, :ico
    const-string v1, ".woff2"
    invoke-virtual {p0, v1}, Ljava/lang/String;->endsWith(Ljava/lang/String;)Z
    move-result v0
    if-nez v0, :woff2
    const-string v1, ".woff"
    invoke-virtual {p0, v1}, Ljava/lang/String;->endsWith(Ljava/lang/String;)Z
    move-result v0
    if-nez v0, :woff
    const-string v0, "application/octet-stream"
    return-object v0
    :html
    const-string v0, "text/html"
    return-object v0
    :js
    const-string v0, "text/javascript"
    return-object v0
    :css
    const-string v0, "text/css"
    return-object v0
    :json
    const-string v0, "application/json"
    return-object v0
    :glb
    const-string v0, "model/gltf-binary"
    return-object v0
    :gltf
    const-string v0, "model/gltf+json"
    return-object v0
    :mp3
    const-string v0, "audio/mpeg"
    return-object v0
    :webp
    const-string v0, "image/webp"
    return-object v0
    :png
    const-string v0, "image/png"
    return-object v0
    :jpg
    const-string v0, "image/jpeg"
    return-object v0
    :svg
    const-string v0, "image/svg+xml"
    return-object v0
    :txt
    const-string v0, "text/plain"
    return-object v0
    :wasm
    const-string v0, "application/wasm"
    return-object v0
    :ico
    const-string v0, "image/x-icon"
    return-object v0
    :woff2
    const-string v0, "font/woff2"
    return-object v0
    :woff
    const-string v0, "font/woff"
    return-object v0
.end method

# Serve the bundled client (assets/www/**) for https://thelastbell.app/**
# so the game runs from a secure origin inside the APK. Anything else
# (or any missing asset) falls through to the network / fails quietly.
.method public shouldInterceptRequest(Landroid/webkit/WebView;Landroid/webkit/WebResourceRequest;)Landroid/webkit/WebResourceResponse;
    .registers 10
    const/4 v0, 0x0
    :try_start_0
    invoke-virtual {p2}, Landroid/webkit/WebResourceRequest;->getUrl()Landroid/net/Uri;
    move-result-object v1
    invoke-virtual {v1}, Landroid/net/Uri;->getHost()Ljava/lang/String;
    move-result-object v2
    if-eqz v2, :not_app
    const-string v3, "thelastbell.app"
    invoke-virtual {v3, v2}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z
    move-result v3
    if-eqz v3, :not_app
    invoke-virtual {v1}, Landroid/net/Uri;->getPath()Ljava/lang/String;
    move-result-object v2
    if-eqz v2, :path_default
    const-string v3, "/"
    invoke-virtual {v3, v2}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z
    move-result v3
    if-nez v3, :path_default
    goto :path_ready
    :path_default
    const-string v2, "/index.html"
    :path_ready
    const-string v3, "/"
    invoke-virtual {v2, v3}, Ljava/lang/String;->startsWith(Ljava/lang/String;)Z
    move-result v3
    if-eqz v3, :path_stripped
    const/4 v3, 0x1
    invoke-virtual {v2, v3}, Ljava/lang/String;->substring(I)Ljava/lang/String;
    move-result-object v2
    :path_stripped
    new-instance v3, Ljava/lang/StringBuilder;
    invoke-direct {v3}, Ljava/lang/StringBuilder;-><init>()V
    const-string v4, "www/"
    invoke-virtual {v3, v4}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v3
    invoke-virtual {v3, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v3
    invoke-virtual {v3}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;
    move-result-object v3
    iget-object v4, p0, Lcom/bharatweb/lastbell/MainActivity$Client;->activity:Lcom/bharatweb/lastbell/MainActivity;
    invoke-virtual {v4}, Landroid/app/Activity;->getAssets()Landroid/content/res/AssetManager;
    move-result-object v4
    invoke-virtual {v4, v3}, Landroid/content/res/AssetManager;->open(Ljava/lang/String;)Ljava/io/InputStream;
    move-result-object v4
    invoke-static {v2}, Lcom/bharatweb/lastbell/MainActivity$Client;->mimeFor(Ljava/lang/String;)Ljava/lang/String;
    move-result-object v2
    new-instance v3, Landroid/webkit/WebResourceResponse;
    const/4 v5, 0x0
    invoke-direct {v3, v2, v5, v4}, Landroid/webkit/WebResourceResponse;-><init>(Ljava/lang/String;Ljava/lang/String;Ljava/io/InputStream;)V
    move-object v0, v3
    goto :finish
    :not_app
    goto :finish
    :try_end_0
    .catch Ljava/lang/Exception; {:try_start_0 .. :try_end_0} :catch_0
    :catch_0
    const/4 v0, 0x0
    :finish
    return-object v0
.end method

# Microphone: grant audio capture to the game page when it asks
# (the OS-level RECORD_AUDIO permission is requested on the splash screen).
.method public onPermissionRequest(Landroid/webkit/WebView;Landroid/webkit/PermissionRequest;)V
    .registers 9
    invoke-virtual {p2}, Landroid/webkit/PermissionRequest;->getResources()[Ljava/lang/String;
    move-result-object v0
    array-length v1, v0
    const/4 v2, 0x0
    :loop
    if-ge v2, v1, :deny
    aget-object v3, v0, v2
    sget-object v4, Landroid/webkit/PermissionRequest;->RESOURCE_AUDIO_CAPTURE:Ljava/lang/String;
    invoke-virtual {v4, v3}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z
    move-result v3
    if-nez v3, :grant
    add-int/lit8 v2, v2, 0x1
    goto :loop
    :grant
    sget-object v3, Landroid/webkit/PermissionRequest;->RESOURCE_AUDIO_CAPTURE:Ljava/lang/String;
    filled-new-array {v3}, [Ljava/lang/String;
    move-result-object v3
    invoke-virtual {p2, v3}, Landroid/webkit/PermissionRequest;->grant([Ljava/lang/String;)V
    return-void
    :deny
    invoke-virtual {p2}, Landroid/webkit/PermissionRequest;->deny()V
    return-void
.end method
