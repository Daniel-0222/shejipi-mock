/**
 * shejipi.com Mock - Main JavaScript
 * Handles interactivity: comments, likes, search, mobile nav
 */

document.addEventListener('DOMContentLoaded', function() {

    // === Comment Form Handler ===
    const commentForm = document.getElementById('comment-form');
    if (commentForm) {
        commentForm.addEventListener('submit', function(e) {
            e.preventDefault();
            const formData = new FormData(this);
            const data = {
                article_id: formData.get('article_id'),
                author_name: formData.get('author_name'),
                content: formData.get('content')
            };

            // Validate
            if (!data.author_name || !data.author_name.trim()) {
                showFlash('请输入您的昵称', 'error');
                return;
            }
            if (!data.content || !data.content.trim()) {
                showFlash('请输入评论内容', 'error');
                return;
            }

            const submitBtn = commentForm.querySelector('.comment-form__submit');
            submitBtn.disabled = true;
            submitBtn.textContent = '提交中...';

            fetch('/api/comment', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify(data)
            })
            .then(function(r) { return r.json(); })
            .then(function(result) {
                if (result.success) {
                    addCommentToDOM(result.comment);
                    commentForm.reset();
                    showFlash('评论发表成功！', 'success');
                } else {
                    showFlash(result.message || '评论提交失败，请重试', 'error');
                }
            })
            .catch(function() {
                showFlash('网络错误，请重试', 'error');
            })
            .finally(function() {
                submitBtn.disabled = false;
                submitBtn.textContent = '发表评论';
            });
        });
    }

    // === Like Button Handler ===
    document.querySelectorAll('.comment__like-btn').forEach(function(btn) {
        btn.addEventListener('click', function() {
            var self = this;
            var commentId = self.dataset.commentId;

            if (self.classList.contains('liked')) {
                return; // Already liked
            }

            fetch('/api/like/' + commentId, { method: 'POST' })
                .then(function(r) { return r.json(); })
                .then(function(result) {
                    if (result.success) {
                        self.querySelector('.like-count').textContent = result.likes;
                        self.classList.add('liked');
                    }
                })
                .catch(function() {
                    // Silently fail for likes
                });
        });
    });

    // === Search Input Handler ===
    var searchInput = document.querySelector('.nav-search__input');
    if (searchInput) {
        searchInput.addEventListener('keypress', function(e) {
            if (e.key === 'Enter') {
                var query = this.value.trim();
                if (query) {
                    window.location.href = '/search?q=' + encodeURIComponent(query);
                }
            }
        });
    }

    // Search page form
    var searchForm = document.querySelector('.search-form');
    if (searchForm) {
        searchForm.addEventListener('submit', function(e) {
            e.preventDefault();
            var input = this.querySelector('.search-form__input');
            var query = input.value.trim();
            if (query) {
                window.location.href = '/search?q=' + encodeURIComponent(query);
            }
        });
    }

    // === Mobile Nav Toggle ===
    var navToggle = document.querySelector('.nav-toggle');
    if (navToggle) {
        navToggle.addEventListener('click', function() {
            var navLinks = document.querySelector('.nav-links');
            navLinks.classList.toggle('active');

            // Animate hamburger
            this.classList.toggle('open');
        });
    }

    // Close mobile nav when clicking outside
    document.addEventListener('click', function(e) {
        var navLinks = document.querySelector('.nav-links');
        var navToggle = document.querySelector('.nav-toggle');
        if (navLinks && navLinks.classList.contains('active')) {
            if (!navLinks.contains(e.target) && !navToggle.contains(e.target)) {
                navLinks.classList.remove('active');
                navToggle.classList.remove('open');
            }
        }
    });

    // === Smooth scroll for anchor links ===
    document.querySelectorAll('a[href^="#"]').forEach(function(anchor) {
        anchor.addEventListener('click', function(e) {
            var targetId = this.getAttribute('href');
            if (targetId && targetId !== '#') {
                var target = document.querySelector(targetId);
                if (target) {
                    e.preventDefault();
                    target.scrollIntoView({ behavior: 'smooth', block: 'start' });
                }
            }
        });
    });

    // === Image lazy loading fallback ===
    if ('IntersectionObserver' in window) {
        var imageObserver = new IntersectionObserver(function(entries) {
            entries.forEach(function(entry) {
                if (entry.isIntersecting) {
                    var img = entry.target;
                    if (img.dataset.src) {
                        img.src = img.dataset.src;
                        img.removeAttribute('data-src');
                        img.classList.add('loaded');
                    }
                    imageObserver.unobserve(img);
                }
            });
        }, { rootMargin: '50px 0px' });

        document.querySelectorAll('img[data-src]').forEach(function(img) {
            imageObserver.observe(img);
        });
    }

    // === Back to top button ===
    var backToTop = document.querySelector('.back-to-top');
    if (backToTop) {
        window.addEventListener('scroll', function() {
            if (window.scrollY > 400) {
                backToTop.classList.add('visible');
            } else {
                backToTop.classList.remove('visible');
            }
        });

        backToTop.addEventListener('click', function() {
            window.scrollTo({ top: 0, behavior: 'smooth' });
        });
    }

});

/**
 * Add a new comment to the DOM without page reload
 */
function addCommentToDOM(comment) {
    var list = document.querySelector('.comment-list');
    if (!list) return;

    var div = document.createElement('div');
    div.className = 'comment';
    div.innerHTML =
        '<div class="comment__header">' +
            '<div class="comment__avatar" style="background: linear-gradient(135deg, #667eea, #764ba2);"></div>' +
            '<span class="comment__author">' + escapeHtml(comment.author_name) + '</span>' +
            '<span class="comment__date">' + escapeHtml(comment.created_at) + '</span>' +
        '</div>' +
        '<div class="comment__content">' + escapeHtml(comment.content) + '</div>' +
        '<div class="comment__actions">' +
            '<button class="comment__like-btn" data-comment-id="' + comment.id + '">' +
                '\u2665 <span class="like-count">0</span>' +
            '</button>' +
        '</div>';

    // Attach like handler to new comment
    var likeBtn = div.querySelector('.comment__like-btn');
    likeBtn.addEventListener('click', function() {
        var self = this;
        var commentId = self.dataset.commentId;
        if (self.classList.contains('liked')) return;

        fetch('/api/like/' + commentId, { method: 'POST' })
            .then(function(r) { return r.json(); })
            .then(function(result) {
                if (result.success) {
                    self.querySelector('.like-count').textContent = result.likes;
                    self.classList.add('liked');
                }
            });
    });

    list.prepend(div);

    // Animate entry
    div.style.opacity = '0';
    div.style.transform = 'translateY(-10px)';
    requestAnimationFrame(function() {
        div.style.transition = 'opacity 0.3s ease, transform 0.3s ease';
        div.style.opacity = '1';
        div.style.transform = 'translateY(0)';
    });
}

/**
 * Show flash message
 */
function showFlash(message, type) {
    // Remove existing flash messages
    var existing = document.querySelectorAll('.flash-message');
    existing.forEach(function(el) { el.remove(); });

    var flash = document.createElement('div');
    flash.className = 'flash-message flash-message--' + (type || 'info');
    flash.textContent = message;

    // Insert at the top of content area or comment form
    var target = document.querySelector('.comments-section') || document.querySelector('.content-area') || document.body;
    target.insertBefore(flash, target.firstChild);

    // Auto-remove after 4 seconds
    setTimeout(function() {
        flash.style.transition = 'opacity 0.3s ease';
        flash.style.opacity = '0';
        setTimeout(function() { flash.remove(); }, 300);
    }, 4000);
}

/**
 * Escape HTML to prevent XSS
 */
function escapeHtml(text) {
    var div = document.createElement('div');
    div.appendChild(document.createTextNode(text));
    return div.innerHTML;
}
