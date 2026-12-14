```{=html}
<div class="publications">
<% let group = null; %>
<% for (const [index, item] of items.entries()) { %>
<% if (item.group !== group) { group = item.group; %>
<h2 class="publication-group"><%- group %></h2>
<% } %>
<div class="publication">
  <div class="publication-title"><%= item.title %></div>
  <div class="publication-authors"><%= item.authors %></div>
  <div class="publication-venue"><%= item.venue %><% if (item.year) { %>, <%- item.year %><% } %></div>
  <div class="publication-links">
    <% if (item.arxiv) { %><a class="btn btn-outline-primary btn-sm" href="<%- item.arxiv %>">arXiv</a><% } %>
    <% if (item.ads) { %><a class="btn btn-outline-primary btn-sm" href="<%- item.ads %>">ADS</a><% } %>
    <% if (item.doi) { %><a class="btn btn-outline-primary btn-sm" href="<%- item.doi %>">DOI</a><% } %>
    <% if (item.abstract) { %><button class="btn btn-outline-primary btn-sm" type="button" data-bs-toggle="collapse" data-bs-target="#abstract-<%- index %>">Abs</button><% } %>
    <% if (item.code) { %><a class="btn btn-outline-primary btn-sm" href="<%- item.code %>">Code</a><% } %>
  </div>
  <% if (item.abstract) { %><div class="collapse publication-abstract" id="abstract-<%- index %>"><%= item.abstract %></div><% } %>
</div>
<% } %>
</div>
```
