```{=html}
<div class="selected-publications">
<% for (const [index, item] of items.entries()) { %>
<div class="selected-publication">
  <img src="<%- item.image %>" alt="<%- item.title %>">
  <div class="publication">
    <div class="publication-title"><%= item.title %></div>
    <div class="publication-authors"><%= item.authors %></div>
    <div class="publication-venue"><%= item.venue %><% if (item.year) { %>, <%- item.year %><% } %></div>
    <div class="publication-links">
      <% if (item.arxiv) { %><a class="btn btn-outline-primary btn-sm" href="<%- item.arxiv %>">arXiv</a><% } %>
      <% if (item.ads) { %><a class="btn btn-outline-primary btn-sm" href="<%- item.ads %>">ADS</a><% } %>
      <% if (item.doi) { %><a class="btn btn-outline-primary btn-sm" href="<%- item.doi %>">DOI</a><% } %>
      <% if (item.abstract) { %><button class="btn btn-outline-primary btn-sm" type="button" data-bs-toggle="collapse" data-bs-target="#selected-abstract-<%- index %>">Abs</button><% } %>
      <% if (item.code) { %><a class="btn btn-outline-primary btn-sm" href="<%- item.code %>">Code</a><% } %>
    </div>
    <% if (item.abstract) { %><div class="collapse publication-abstract" id="selected-abstract-<%- index %>"><%= item.abstract %></div><% } %>
  </div>
</div>
<% } %>
</div>
```
