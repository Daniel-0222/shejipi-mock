"""
Flask application for shejipi.com mock site.
设计癖 - Design Addiction/Obsession - Chinese design media platform.
"""

from datetime import datetime
from flask import (
    Flask, render_template, request, redirect, url_for,
    jsonify, flash, session, abort,
)
import data

app = Flask(__name__)
app.secret_key = "shejipi-mock-secret-key-2025"

# ─── Initialize data ──────────────────────────────────────────
data.init_data()


# ─── Template helpers ─────────────────────────────────────────

@app.context_processor
def inject_globals():
    """Inject global variables into all templates."""
    current_user = None
    if "user_id" in session:
        for u in data.users:
            if u.id == session["user_id"]:
                current_user = u
                break

    return {
        "categories": data.categories,
        "current_user": current_user,
        "now": datetime.now(),
    }


@app.template_global()
def csrf_token():
    """Return a dummy CSRF token for mock purposes."""
    return "mock-csrf-token-shejipi-2025"


# ─── Error handlers ───────────────────────────────────────────

@app.errorhandler(404)
def page_not_found(e):
    return render_template("404.html"), 404


# ─── Main routes ──────────────────────────────────────────────

@app.route("/")
def index():
    page = request.args.get("page", 1, type=int)
    all_articles = sorted(data.articles, key=lambda a: a.created_at, reverse=True)
    page_articles, pagination = data.paginate(all_articles, page, per_page=12)

    trending = data.get_trending_articles(5)

    return render_template(
        "index.html",
        articles=page_articles,
        pagination=pagination,
        trending_articles=trending,
        tags=data.tags[:20],
    )


@app.route("/category/<slug>")
def category(slug):
    cat = data.get_category(slug)
    if not cat:
        abort(404)

    page = request.args.get("page", 1, type=int)
    cat_articles = sorted(
        data.get_articles_by_category(slug),
        key=lambda a: a.created_at,
        reverse=True,
    )
    page_articles, pagination = data.paginate(cat_articles, page, per_page=12)

    return render_template(
        "category.html",
        category=cat,
        articles=page_articles,
        pagination=pagination,
    )


@app.route("/article/<int:id>")
def article(id):
    art = data.get_article(id)
    if not art:
        abort(404)

    art.view_count += 1
    comments = data.get_comments_for_article(id)
    related = data.get_related_articles(art, 4)

    return render_template(
        "article.html",
        article=art,
        comments=comments,
        related_articles=related,
    )


@app.route("/search")
def search():
    query = request.args.get("q", "").strip()
    cat_slug = request.args.get("category", "").strip()
    page = request.args.get("page", 1, type=int)

    if query:
        results = data.search_articles(query, cat_slug if cat_slug else None)
        results = sorted(results, key=lambda a: a.created_at, reverse=True)
    else:
        results = []

    page_articles, pagination = data.paginate(results, page, per_page=12)

    return render_template(
        "search.html",
        query=query,
        selected_category=cat_slug,
        articles=page_articles,
        pagination=pagination,
        total_results=len(results),
    )


@app.route("/author/<int:id>")
def author(id):
    auth = data.get_author(id)
    if not auth:
        abort(404)

    page = request.args.get("page", 1, type=int)
    auth_articles = sorted(
        data.get_articles_by_author(id),
        key=lambda a: a.created_at,
        reverse=True,
    )
    page_articles, pagination = data.paginate(auth_articles, page, per_page=12)
    total_views = sum(a.view_count for a in auth_articles)

    return render_template(
        "author.html",
        author=auth,
        articles=page_articles,
        pagination=pagination,
        article_count=len(auth_articles),
        total_views=total_views,
    )


@app.route("/tag/<slug>")
def tag(slug):
    t = data.get_tag(slug)
    if not t:
        abort(404)

    page = request.args.get("page", 1, type=int)
    tag_articles = sorted(
        data.get_articles_by_tag(slug),
        key=lambda a: a.created_at,
        reverse=True,
    )
    page_articles, pagination = data.paginate(tag_articles, page, per_page=12)

    return render_template(
        "tag.html",
        tag=t,
        articles=page_articles,
        pagination=pagination,
        total_results=len(tag_articles),
    )


@app.route("/competitions")
def competitions():
    status_filter = request.args.get("status", "").strip()
    page = request.args.get("page", 1, type=int)

    if status_filter:
        filtered = [c for c in data.competitions if c.status == status_filter]
    else:
        filtered = list(data.competitions)

    page_items, pagination = data.paginate(filtered, page, per_page=12)

    return render_template(
        "competitions.html",
        competitions=page_items,
        pagination=pagination,
        status_filter=status_filter,
    )


@app.route("/competition/<int:id>")
def competition_detail(id):
    comp = data.get_competition(id)
    if not comp:
        abort(404)

    return render_template("competition_detail.html", competition=comp)


# ─── Auth routes (mock) ──────────────────────────────────────

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "")
        password = request.form.get("password", "")
        user = data.get_user_by_email(email)
        if user and user.password == password:
            session["user_id"] = user.id
            user.is_authenticated = True
            flash("登录成功！", "success")
            return redirect(url_for("index"))
        return render_template("login.html", error="邮箱或密码错误")
    return render_template("login.html", error=None)


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")
        password_confirm = request.form.get("password_confirm", "")

        errors = []
        if not name:
            errors.append("请输入用户名")
        if not email:
            errors.append("请输入邮箱地址")
        if len(password) < 6:
            errors.append("密码至少需要6位")
        if password != password_confirm:
            errors.append("两次输入的密码不一致")
        if data.get_user_by_email(email):
            errors.append("该邮箱已被注册")

        if errors:
            return render_template("register.html", errors=errors)

        new_user = data.Obj(
            id=max(u.id for u in data.users) + 1,
            name=name,
            email=email,
            password=password,
            is_authenticated=True,
        )
        data.users.append(new_user)
        session["user_id"] = new_user.id
        flash("注册成功！欢迎来到设计癖。", "success")
        return redirect(url_for("index"))

    return render_template("register.html", errors=None)


@app.route("/logout")
def logout():
    user_id = session.pop("user_id", None)
    if user_id:
        for u in data.users:
            if u.id == user_id:
                u.is_authenticated = False
                break
    flash("已退出登录", "info")
    return redirect(url_for("index"))


@app.route("/profile")
def profile():
    if "user_id" not in session:
        return redirect(url_for("login"))
    return redirect(url_for("index"))


@app.route("/forgot-password")
def forgot_password():
    flash("密码重置功能暂未开放，请联系管理员。", "info")
    return redirect(url_for("login"))


# ─── Static pages ─────────────────────────────────────────────

@app.route("/about")
def about():
    return render_template("base.html", **{
        "content_override": """
        <div style="max-width:700px;margin:40px auto;padding:20px;">
            <h1>关于设计癖</h1>
            <p style="margin-top:20px;line-height:1.8;">设计癖（shejipi.com）是中国领先的设计媒体平台，致力于发现和传播全球优秀设计作品与设计理念。我们关注产品设计、建筑设计、时尚设计、科技创新、创意生活和视觉设计等多个领域。</p>
            <p style="line-height:1.8;">成立以来，我们始终坚持"用设计改变生活"的理念，通过高质量的内容报道和社区互动，连接设计师、品牌和设计爱好者，推动中国设计文化的发展。</p>
        </div>
        """
    })


@app.route("/contact")
def contact():
    return render_template("base.html", **{
        "content_override": """
        <div style="max-width:700px;margin:40px auto;padding:20px;">
            <h1>联系我们</h1>
            <p style="margin-top:20px;">邮箱：contact@shejipi.com</p>
            <p>微信公众号：设计癖</p>
            <p>微博：@设计癖</p>
            <p>地址：北京市朝阳区xxx路xxx号</p>
        </div>
        """
    })


@app.route("/submit")
def submit():
    return render_template("base.html", **{
        "content_override": """
        <div style="max-width:700px;margin:40px auto;padding:20px;">
            <h1>投稿指南</h1>
            <p style="margin-top:20px;line-height:1.8;">欢迎向设计癖投稿！我们接受以下类型的稿件：</p>
            <ul style="margin:10px 0 10px 20px;line-height:2;">
                <li>原创设计作品展示</li>
                <li>设计趋势分析文章</li>
                <li>设计师访谈</li>
                <li>设计展览/活动报道</li>
            </ul>
            <p>投稿邮箱：submit@shejipi.com</p>
        </div>
        """
    })


@app.route("/privacy")
def privacy():
    return render_template("base.html", **{
        "content_override": """
        <div style="max-width:700px;margin:40px auto;padding:20px;">
            <h1>隐私政策</h1>
            <p style="margin-top:20px;line-height:1.8;">设计癖尊重并保护用户的个人隐私。本隐私政策适用于设计癖提供的所有服务。</p>
            <p style="line-height:1.8;">我们收集的信息仅用于提供和改善服务，不会将用户信息出售给第三方。</p>
        </div>
        """
    })


# ─── Comment API ──────────────────────────────────────────────

@app.route("/api/comment", methods=["POST"])
def api_add_comment():
    req_data = request.get_json(silent=True)
    if not req_data:
        return jsonify({"success": False, "error": "Invalid JSON"}), 400

    article_id = req_data.get("article_id")
    author_name = req_data.get("author_name", "").strip()
    content = req_data.get("content", "").strip()

    if not article_id or not author_name or not content:
        return jsonify({"success": False, "error": "Missing fields"}), 400

    article_id = int(article_id)
    art = data.get_article(article_id)
    if not art:
        return jsonify({"success": False, "error": "Article not found"}), 404

    comment = data.add_comment(article_id, author_name, content)

    return jsonify({
        "success": True,
        "comment": {
            "id": comment.id,
            "author_name": comment.author_name,
            "content": comment.content,
            "created_at": comment.created_at.strftime("%Y-%m-%d %H:%M"),
            "like_count": comment.like_count,
        }
    })


@app.route("/article/<int:article_id>/comment", methods=["POST"])
def add_comment(article_id):
    """HTML form-based comment submission."""
    art = data.get_article(article_id)
    if not art:
        abort(404)

    author_name = request.form.get("author_name", "").strip()
    content = request.form.get("content", "").strip()

    if author_name and content:
        data.add_comment(article_id, author_name, content)
        flash("评论发表成功！", "success")
    else:
        flash("请填写完整的评论信息", "error")

    return redirect(url_for("article", id=article_id) + "#comments")


@app.route("/api/like/<int:comment_id>", methods=["POST"])
def api_like_comment(comment_id):
    comment = data.like_comment(comment_id)
    if not comment:
        return jsonify({"success": False, "error": "Comment not found"}), 404

    return jsonify({
        "success": True,
        "likes": comment.like_count,
    })


# ─── Environment routes (hidden) ─────────────────────────────

@app.route("/env/reset")
def env_reset():
    data.init_data()
    return jsonify({"success": True, "message": "Data reset to initial state"})


@app.route("/env/state")
def env_state():
    return jsonify(data.get_state())


@app.route("/env/seed")
def env_seed():
    seed_val = request.args.get("seed", 42, type=int)
    data.seed_data(seed_val)
    return jsonify({"success": True, "message": f"Data reseeded with seed={seed_val}"})


# ─── Run ──────────────────────────────────────────────────────

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
