.class Lcom/bharatweb/lastbell/MainActivity$1;
.super Ljava/lang/Object;
.source "MainActivity.java"

.implements Landroid/lang/Runnable;

.field final synthetic this$0:Lcom/bharatweb/lastbell/MainActivity;

.method constructor <init>(Lcom/bharatweb/lastbell/MainActivity;)V
    .registers 2
    invoke-direct {p0}, Ljava/lang/Object;-><init>()V
    iput-object p1, p0, Lcom/bharatweb/lastbell/MainActivity$1;->this$0:Lcom/bharatweb/lastbell/MainActivity;
    return-void
.end method

.method public run()V
    .registers 2
    iget-object v0, p0, Lcom/bharatweb/lastbell/MainActivity$1;->this$0:Lcom/bharatweb/lastbell/MainActivity;
    invoke-virtual {v0}, Lcom/bharatweb/lastbell/MainActivity;->initWebView()V
    return-void
.end method
