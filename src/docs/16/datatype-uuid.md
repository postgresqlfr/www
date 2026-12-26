<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>8.12. Type UUID</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="datatype-textsearch.html" title="8.11. Types de recherche plein texte" /><link rel="next" href="datatype-xml.html" title="8.13. Type XML" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="datatype.html">Types de données</a></span> » <span class="breadcrumb-node">Type <acronym class="acronym">UUID</acronym></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="datatype-textsearch.html" title="8.11. Types de recherche plein texte">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="datatype.html" title="Chapitre 8. Types de données">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="datatype-xml.html" title="8.13. Type XML">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">8.11. Types de recherche plein texte </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 8.13. Type <acronym class="acronym">XML</acronym></td></tr></table></div><div class="sect1" id="DATATYPE-UUID"><div class="titlepage"><div><div><h2 class="title" style="clear: both">8.12. Type <acronym class="acronym">UUID</acronym> <a href="#DATATYPE-UUID" class="id_link">#</a></h2></div></div></div><a id="id-1.5.7.20.2" class="indexterm"></a><p>
      Le type de données <code class="type">uuid</code> stocke des identifiants universels
      uniques (<acronym class="acronym">UUID</acronym>, acronyme de <span class="foreignphrase"><em class="foreignphrase">Universally
       Unique Identifiers</em></span>) décrits dans les standards
      <a class="ulink" href="https://datatracker.ietf.org/doc/html/rfc4122" target="_top">RFC 4122</a>,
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
     </p></div></div></body></html>