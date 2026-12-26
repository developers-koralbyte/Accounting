/* Koral Advisory site layer, December 2026: scroll reveal and quick forms. */
(function(){
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Reveal cards and blocks as they scroll into view.
  var targets = document.querySelectorAll('.svc-card, .info-box, .cat-block, .ka-card, .ka-tile, .ka-step, details.ka-faq');
  if (!reduce && 'IntersectionObserver' in window) {
    var io = new IntersectionObserver(function(entries){
      entries.forEach(function(e){ if (e.isIntersecting) { e.target.classList.add('ka-in'); io.unobserve(e.target); } });
    }, { threshold: 0.12 });
    targets.forEach(function(el){
      var r = el.getBoundingClientRect();
      if (r.top > window.innerHeight) { el.classList.add('ka-reveal'); io.observe(el); }
    });
  }

  // Any form with data-ka-form posts to Web3Forms and shows the result inline.
  document.querySelectorAll('form[data-ka-form]').forEach(function(form){
    form.addEventListener('submit', function(e){
      e.preventDefault();
      var status = form.querySelector('.ka-form-status');
      var btn = form.querySelector('button[type="submit"]');
      if (btn) btn.disabled = true;
      if (status) { status.textContent = 'Sending...'; status.className = 'ka-form-status'; }
      fetch(form.action, { method: 'POST', headers: { 'Accept': 'application/json' }, body: new FormData(form) })
        .then(function(r){ return r.json(); })
        .then(function(d){
          if (d.success) {
            if (status) { status.textContent = 'Thank you. We have your request and will reply within one business day.'; status.className = 'ka-form-status ok'; }
            form.reset();
            if (window.dataLayer) window.dataLayer.push({ event: 'lead_submitted', form: form.getAttribute('data-ka-form') });
          } else if (status) { status.textContent = d.message || 'That did not go through. Please try again or message us on WhatsApp.'; status.className = 'ka-form-status err'; }
          if (btn) btn.disabled = false;
        })
        .catch(function(){
          if (status) { status.textContent = 'That did not go through. Please try again or message us on WhatsApp.'; status.className = 'ka-form-status err'; }
          if (btn) btn.disabled = false;
        });
    });
  });

  if (document.querySelector('.ka-bar')) document.body.classList.add('ka-has-bar');
})();
