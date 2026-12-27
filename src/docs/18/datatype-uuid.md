---
title: "8.12. Type UUID"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="datatype.html">Types de données</a></span> » <span class="breadcrumb-node">Type <acronym class="acronym">UUID</acronym></span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/datatype-uuid.html">17</a> / <a href="../16/datatype-uuid.html">16</a> / <a href="../15/datatype-uuid.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="datatype-textsearch.html" title="8.11. Types de recherche plein texte">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="datatype.html" title="Chapitre 8. Types de données">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="datatype-xml.html" title="8.13. Type XML">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">8.11. Types de recherche plein texte </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 18.6">Sommaire</a></td><td width="40%" align="right" valign="top"> 8.13. Type <acronym class="acronym">XML</acronym></td></tr></table></div></div>

## 8\.12\. Type <acronym class="acronym">UUID</acronym> { id="DATATYPE-UUID" }

<div class="pgContent"><a id="id-1.5.7.20.2" class="indexterm"></a><p>
      Le type de données <code class="type">uuid</code> stocke des identifiants universels
      uniques (<acronym class="acronym">UUID</acronym>, acronyme de <span class="foreignphrase"><em class="foreignphrase">Universally
       Unique Identifiers</em></span>) décrits dans les standards
      <a class="ulink" href="https://datatracker.ietf.org/doc/html/rfc9562" target="_top">RFC 9562</a>,
      ISO/IEC 9834-8:2005,
      et d'autres encore. (Certains systèmes font référence à ce type de données
      en tant qu'identifiant unique global (ou <acronym class="acronym">GUID</acronym>
      <a id="id-1.5.7.20.3.6" class="indexterm"></a>).) Un identifiant de ce type
      est une quantité sur 128 bits générée par un algorithme adéquat qui a peu
      de chances d'être reproduit par quelqu'un d'autre utilisant le même
      algorithme. Du coup, pour les systèmes distribués, ces identifiants
      fournissent une meilleure garantie d'unicité que ce que pourrait fournir
      une séquence, dont la valeur est unique seulement au sein d'une base
      de données.
     </p><p>
      La RFC 9562 définit 8 versions différentes d'UUID. Chaque version a des
      exigences spécifiques pour générer de nouvelles valeurs UUID, et chaque
      version offre des avantages et des inconvénients distincts.
      <span class="productname">PostgreSQL</span> prend en charge nativement la
      génération d'UUID en utilisant les algorithmes UUIDv4 et UUIDv7.
      Alternativement, les valeurs UUID peuvent être générées en dehors de la
      base de données en utilisant n'importe quel algorithme. Le type de
      données <code class="type">uuid</code> peut être utilisé pour stocker n'importe quel
      UUID, quelle que soit son origine et sa version.
     </p><p>
      Un <acronym class="acronym">UUID</acronym> est écrit comme une séquence de chiffres
      hexadécimaux en minuscule, répartis en différents groupes, séparés par
      un tiret. Plus précisément, il s'agit d'un groupe de huit chiffres
      suivis de trois groupes de quatre chiffres terminés par un groupe de
      douze chiffres, ce qui fait un total de 32 chiffres représentant les
      128 bits. Voici un exemple d'<acronym class="acronym">UUID</acronym> dans sa forme
      standard :
      </p><pre class="programlisting">
a0eebc99-9c0b-4ef8-bb6d-6bb9bd380a11
      </pre><p>
      PostgreSQL accepte aussi d'autres formes en entrée : utilisation
      des majuscules, de crochets englobant le nombre, suppression d'une partie
      ou de tous les tirets, ajout d'un tiret après n'importe quel groupe de quatre
      chiffres.
      Voici quelques exemples :
      </p><pre class="programlisting">
A0EEBC99-9C0B-4EF8-BB6D-6BB9BD380A11
{a0eebc99-9c0b-4ef8-bb6d-6bb9bd380a11}
a0eebc999c0b4ef8bb6d6bb9bd380a11
a0ee-bc99-9c0b-4ef8-bb6d-6bb9-bd38-0a11
{a0eebc99-9c0b4ef8-bb6d6bb9-bd380a11}
      </pre><p>
      L'affichage est toujours dans la forme standard.
     </p><p>
      Voir <a class="xref" href="functions-uuid.html" title="9.14. Fonctions UUID">Section 9.14</a> pour savoir comment générer un
      UUID dans <span class="productname">PostgreSQL</span>.
     </p></div>
