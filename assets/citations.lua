--[[
  Bristol — citations de source masquées à la publication (filtre Quarto)
  --------------------------------------------------------------------------
  Les fichiers .qmd citent leurs sources entre crochets : [poly, p. 78],
  [notes, f. 1 v°], [sujet-2016]… (conventions.md § 3.1). Ces citations restent
  dans les sources pour la traçabilité, mais ne sont pas affichées sur le site
  (décision d'Armand du 4 décembre 2026 : pas de détails de fabrication pour les
  lecteurs).

  Une suite « [ … ] » écrite en texte (hors formule, code et lien) est une
  citation si son premier mot est :
    - l'identifiant d'une source déclarée dans le front matter de la page
      (champ sources, sous-champ id) ;
    - ou un identifiant (lettre, puis lettres, chiffres, tirets) suivi de
      « , p. » ou « , f. » (source déclarée dans une autre page).
  Ainsi [n], [a, b] ou [x, Fe] ne sont jamais touchés.

  Pour afficher les citations sur une page : citations-visibles: true.
]]

local ids = {}
local actif = true

local function est_citation(inner)
  local premier, reste = inner:match("^([%w%-]+)(.*)$")
  if not premier then return false end
  if ids[premier] then return true end
  if not premier:match("^%l[%l%d%-]*$") then return false end
  return reste:match("^,%s*[pf]%.") ~= nil
end

local function texte(el)
  if el.t == "Str" then return el.text end
  if el.t == "Space" or el.t == "SoftBreak" then return " " end
  return nil
end

-- Retire les citations d'une liste d'éléments en ligne.
local function nettoyer(inlines)
  local out = pandoc.List()
  local i, n = 1, #inlines
  while i <= n do
    local el = inlines[i]
    local fait = false
    if el.t == "Str" then
      local debut = el.text:find("%[", 1)
      if debut then
        -- Cherche le « ] » fermant dans les éléments suivants (Str et espaces seulement).
        local acc, j = el.text:sub(debut + 1), i
        local fin = acc:find("%]")
        while not fin and j < n do
          local t = texte(inlines[j + 1])
          if not t then break end
          j = j + 1
          acc = acc .. t
          fin = acc:find("%]")
        end
        if fin then
          local inner = acc:sub(1, fin - 1)
          local apres = acc:sub(fin + 1)
          if not inner:find("%[") and est_citation(inner) then
            local avant = el.text:sub(1, debut - 1)
            local sauter_espace = false
            if avant:sub(-1) == "(" then
              if apres:sub(1, 1) == ")" then
                -- « ([poly, p. 3]) » : parenthèses vides retirées.
                avant, apres = avant:sub(1, -2), apres:sub(2)
              elseif apres == "," then
                -- « ([poly, p. 3], « … » » : la virgule et l'espace qui suivent partent aussi.
                apres, sauter_espace = "", true
              elseif apres:sub(1, 1) == "," then
                apres = apres:sub(2)
              end
            end
            if avant == "" then
              while #out > 0 and (out[#out].t == "Space" or out[#out].t == "SoftBreak") do
                out:remove(#out)
              end
              -- « du cours, [poly, p. 3]) » : pas de virgule devant la parenthèse fermante.
              local prec = out[#out]
              if prec and prec.t == "Str" and apres:match("^[%)%.]") then
                prec.text = prec.text:gsub("[,;]$", "")
              end
            end
            if avant ~= "" then out:insert(pandoc.Str(avant)) end
            if apres ~= "" then out:insert(pandoc.Str(apres)) end
            i = j + 1
            if sauter_espace and inlines[i] and (inlines[i].t == "Space" or inlines[i].t == "SoftBreak") then
              i = i + 1
            end
            fait = true
          end
        end
      end
    end
    if not fait then
      out:insert(el)
      i = i + 1
    end
  end
  -- Pas d'espace laissée en tête de liste (paragraphe qui commençait par une citation).
  while #out > 0 and (out[1].t == "Space" or out[1].t == "SoftBreak") do out:remove(1) end
  return out
end

return {
  {
    Meta = function(meta)
      if meta["citations-visibles"] == true then actif = false end
      local s = meta.sources
      if type(s) == "table" then
        for _, src in ipairs(s) do
          if type(src) == "table" and src.id then
            ids[pandoc.utils.stringify(src.id)] = true
          end
        end
      end
    end,
  },
  {
    Inlines = function(inlines)
      if not actif then return nil end
      return nettoyer(inlines)
    end,
    -- Commentaires HTML (<!-- … -->) : notes de travail, jamais publiés dans le code des pages.
    RawBlock = function(el)
      if el.format:match("html") and el.text:match("^%s*<!%-%-.*%-%->%s*$") then return {} end
    end,
    RawInline = function(el)
      if el.format:match("html") and el.text:match("^<!%-%-.*%-%->$") then return {} end
    end,
  },
}
