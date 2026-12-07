// 语言下拉：点击别处或按 Esc 收起
document.addEventListener('click', function (e) {
  document.querySelectorAll('details.langsel[open]').forEach(function (d) { if (!d.contains(e.target)) d.open = false; });
});
document.addEventListener('keydown', function (e) {
  if (e.key === 'Escape') document.querySelectorAll('details.langsel[open]').forEach(function (d) { d.open = false; });
});

// 预约 FDE 表单：校验后显示公司电话，客户可以直接打过来，不必干等回电。
// 表单数据要真正送达，需在 <form data-endpoint="..."> 填写接收地址（企业微信机器人、表单服务或自有接口）。
document.addEventListener('DOMContentLoaded', function () {
  var form = document.querySelector('form.book');
  if (!form) return;
  var done = document.querySelector('.done');
  var err = form.querySelector('.err');
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var company = form.company.value.trim();
    var contact = form.contact.value.trim();
    var needs = Array.prototype.map.call(form.querySelectorAll('input[name=need]:checked'), function (i) { return i.value; });
    var msg = form.dataset;
    if (!company) { err.textContent = msg.errCompany; form.company.focus(); return; }
    if (!/[0-9]{6,}/.test(contact.replace(/[\s-]/g, '')) && contact.indexOf('@') < 0) { err.textContent = msg.errContact; form.contact.focus(); return; }
    if (!needs.length) { err.textContent = msg.errNeed; return; }
    err.textContent = '';
    var payload = { company: company, contact: contact, needs: needs, page: location.pathname, time: new Date().toISOString() };
    if (form.dataset.endpoint) {
      fetch(form.dataset.endpoint, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(payload) }).catch(function () {});
    }
    form.hidden = true;
    done.classList.add('show');
    done.scrollIntoView({ behavior: 'smooth', block: 'center' });
  });
});
