---
title: "Annexe B. Support de date/heure"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-node">Support de date/heure</span><div class="supported-versions">Supported Versions: <a href="../18/datetime-appendix.html">18</a> / <a href="../17/datetime-appendix.html">17</a> / <a href="../16/datetime-appendix.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="errcodes-appendix.html" title="Annexe A. Codes d'erreur de PostgreSQL">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="appendixes.html" title="Partie VIII. Annexes">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="datetime-input-rules.html" title="B.1. Interprétation des Date/Heure saisies">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">Annexe A. Codes d'erreur de <span class="productname">PostgreSQL</span> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> B.1. Interprétation des Date/Heure saisies</td></tr></table></div></div>

## Annexe B\. Support de date/heure { id="DATETIME-APPENDIX" }

<div class="pgContent"><div class="toc"><p><strong>Table des matières</strong></p><dl class="toc"><dt><span class="sect1"><a href="datetime-input-rules.html">B.1. Interprétation des Date/Heure saisies</a></span></dt><dt><span class="sect1"><a href="datetime-invalid-input.html">B.2. Gestion des horodatages ambigus ou invalides</a></span></dt><dt><span class="sect1"><a href="datetime-keywords.html">B.3. Mots-clés Date/Heure</a></span></dt><dt><span class="sect1"><a href="datetime-config-files.html">B.4. Fichiers de configuration date/heure</a></span></dt><dt><span class="sect1"><a href="datetime-posix-timezone-specs.html">B.5. Spécification <acronym class="acronym">POSIX</acronym> des fuseaux horaires</a></span></dt><dt><span class="sect1"><a href="datetime-units-history.html">B.6. Histoire des unités</a></span></dt><dt><span class="sect1"><a href="datetime-julian-dates.html">B.7. Dates Julien</a></span></dt></dl></div><p>
  <span class="productname">PostgreSQL</span> utilise un analyseur heuristique interne
  pour le support des dates/heures saisies. Les dates et heures, saisies
  sous la forme de chaînes de caractères, sont découpées en champs distincts
  après détermination du type d'information contenue dans chaque champ. Chaque champ est
  interprété ; une valeur peut lui être affectée, il peut être ignoré ou
  encore être rejeté. Le parseur contient des tables de recherche internes
  pour tous les champs textuels y compris les mois, les jours de la semaine et
  les fuseaux horaires.
 </p><p>
  Cette annexe décrit le contenu des tables de
  correspondance et les méthodes utilisées par le parseur pour décoder
  les dates et heures.
 </p></div>
