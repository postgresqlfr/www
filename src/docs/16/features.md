---
title: "Annexe D. Conformité SQL"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-node">Conformité SQL</span><div class="supported-versions">Supported Versions: <a href="../18/features.html">18</a> / <a href="../17/features.html">17</a> / <strong>16</strong> / <a href="../15/features.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-keywords-appendix.html" title="Annexe C. Mots-clés SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Annexe C. Mots-clés SQL</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="appendixes.html" title="Partie VIII. Annexes"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/features.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="features-sql-standard.html" title="D.1. Fonctionnalités supportées">D.1. Fonctionnalités supportées <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## Annexe D\. Conformité SQL { id="FEATURES" }

<div class="pgContent"><div class="toc"><p><strong>Table des matières</strong></p><dl class="toc"><dt><span class="sect1"><a href="features-sql-standard.html">D.1. Fonctionnalités supportées</a></span></dt><dt><span class="sect1"><a href="unsupported-features-sql-standard.html">D.2. Fonctionnalités non supportées</a></span></dt><dt><span class="sect1"><a href="xml-limits-conformance.html">D.3. Limitations XML et conformité à SQL/XML</a></span></dt><dd><dl><dt><span class="sect2"><a href="xml-limits-conformance.html#FUNCTIONS-XML-LIMITS-XPATH1">D.3.1. Les requêtes sont limitées à XPath 1.0</a></span></dt><dt><span class="sect2"><a href="xml-limits-conformance.html#FUNCTIONS-XML-LIMITS-POSTGRESQL">D.3.2. 
    Limites accidentelles de l'implémentation
   </a></span></dt></dl></dd></dl></div><p>
  Cette section explique dans quelle mesure <span class="productname">PostgreSQL</span>
  se conforme à la norme SQL en vigueur. Les informations qui suivent ne représentent pas
  une liste exhaustive de conformance, mais présentent les thèmes principaux
  utilement et raisonnablement détaillés.
 </p><p>
  Le nom complet du standard SQL est ISO/IEC 9075 <span class="quote">« <span class="quote">Database Language
   SQL</span> »</span>. Le standard est modifié de temps en temps. La mise à jour
  la plus récente est apparue en 2023. La version 2023 a la référence
  ISO/IEC 9075:2023, ou plus simplement SQL:2023. Les versions antérieures sont
  SQL:2016, SQL:2011, SQL:2008, SQL:2006, SQL:2003, SQL:1999 et SQL-92.
  Chaque version remplace la précédente. Il n'y a donc aucun mérite à revendiquer
  une compatibilité avec une version antérieure du standard.
 </p><p>
  Le développement de <span class="productname">PostgreSQL</span> respecte le
  standard en vigueur, tant que celui-ci ne s'oppose pas aux fonctionnalités
  traditionnelles ou au bon sens. Un grand nombre des fonctionnalités
  requises par le standard SQL sont
  déjà supportées. Parfois avec une syntaxe ou un fonctionnement légèrement
  différents. Une meilleure compatibilité est attendue pour les prochaines
  versions.
 </p><p>
  <acronym class="acronym">SQL-92</acronym> définit trois niveaux de conformité :
  basique (<span class="foreignphrase"><em class="foreignphrase">Entry</em></span>), intermédiaire
  (<span class="foreignphrase"><em class="foreignphrase">Intermediate</em></span>) et complète
  (<span class="foreignphrase"><em class="foreignphrase">Full</em></span>).
  La majorité des systèmes de gestion de bases
  de données se prétendaient compatibles au standard <acronym class="acronym">SQL</acronym>
  dès lors qu'ils se conformaient au niveau Entry ; l'ensemble
  des fonctionnalités des niveaux Intermediate et Full étaient, soit trop
  volumineux, soit en conflit avec les fonctionnalités implémentées.
 </p><p>
  À partir de <acronym class="acronym">SQL99</acronym>, le standard SQL définit un
  vaste ensemble de fonctionnalités individuelles à la place des trois niveaux
  de fonctionnalités définis dans <acronym class="acronym">SQL-92</acronym>. Une
  grande partie représente les fonctionnalités <span class="quote">« <span class="quote">centrales</span> »</span> que
  chaque implantation conforme de SQL doit fournir. Les fonctionnalités
  restantes sont purement optionnelles.
 </p><p>
  Le standard est divisé en un certain nombre de parties, chacune ayant un
  nom raccourci :

  </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>ISO/IEC 9075-1 Framework (SQL/Framework)</p><a id="id-1.11.5.7.1.1.2" class="indexterm"></a></li><li class="listitem"><p>ISO/IEC 9075-2 Foundation (SQL/Foundation)</p><a id="id-1.11.5.7.1.2.2" class="indexterm"></a></li><li class="listitem"><p>ISO/IEC 9075-3 Call Level Interface (SQL/CLI)</p><a id="id-1.11.5.7.1.3.2" class="indexterm"></a></li><li class="listitem"><p>ISO/IEC 9075-4 Persistent Stored Modules (SQL/PSM)</p><a id="id-1.11.5.7.1.4.2" class="indexterm"></a></li><li class="listitem"><p>ISO/IEC 9075-9 Management of External Data (SQL/MED)</p><a id="id-1.11.5.7.1.5.2" class="indexterm"></a></li><li class="listitem"><p>ISO/IEC 9075-10 Object Language Bindings (SQL/OLB)</p><a id="id-1.11.5.7.1.6.2" class="indexterm"></a></li><li class="listitem"><p>ISO/IEC 9075-11 Information and Definition Schemas (SQL/Schemata)</p><a id="id-1.11.5.7.1.7.2" class="indexterm"></a></li><li class="listitem"><p>ISO/IEC 9075-13 Routines and Types using the Java Language (SQL/JRT)</p><a id="id-1.11.5.7.1.8.2" class="indexterm"></a></li><li class="listitem"><p>ISO/IEC 9075-14 XML-related specifications (SQL/XML)</p><a id="id-1.11.5.7.1.9.2" class="indexterm"></a></li><li class="listitem"><p>ISO/IEC 9075-15 Multi-dimensional arrays (SQL/MDA)</p><a id="id-1.11.5.7.1.10.2" class="indexterm"></a></li><li class="listitem"><p>ISO/IEC 9075-16 Property Graph Queries (SQL/PGQ)</p><a id="id-1.11.5.7.1.11.2" class="indexterm"></a></li></ul></div><p>

  Notez que certains des numéros ne sont pas (ou plus) utilisés.
 </p><p>
  <span class="productname">PostgreSQL</span> couvre les parties 1, 2, 9, 11 et 14.
  La partie 3 est couverte par l'interface ODBC, et la partie 13 est couverte
  par le plugin PL/Java, mais une conformance exacte n'est pas actuellement
  vérifiée par ses composants. Il n'y a pas actuellement d'implantations des
  parties 4, 10, 15 et 16 pour <span class="productname">PostgreSQL</span>.
 </p><p>
  PostgreSQL supporte la plupart des fonctionnalités majeures de SQL:2023. Sur
  les 177 fonctionnalités requises pour une conformité
  «  centrale  » complète (<span class="foreignphrase"><em class="foreignphrase">full Core
   conformance</em></span>), PostgreSQL se conforme à plus de
  170. De plus, il existe une longue liste de
  fonctionnalités optionnelles supportées. À la date de rédaction de ce
  document, aucune version de quelque système de gestion de bases de
  données que ce soit n'affiche une totale conformité au cœur de SQL:2023.
 </p><p>
  Les deux sections qui suivent présentent la liste des
  fonctionnalités supportées par <span class="productname">PostgreSQL</span> et
  celle des fonctionnalités définies dans <acronym class="acronym">SQL:2023</acronym> qui
  ne sont pas encore prises en compte. Ces deux listes sont
  approximatives : certains détails d'une fonctionnalité présentée comme
  supportée peuvent ne pas être conformes, alors que de grandes parties d'une
  fonctionnalité non supportée peuvent être implémentées.
  La documentation principale fournit les informations précises sur ce qui est,
  ou non, supporté.
 </p><div class="note"><h3 class="title">Note</h3><p>
   Les codes de fonctionnalité contenant un tiret sont des sous-fonctionnalités.
   Si une sous-fonctionnalité n'est pas supportée, la fonctionnalité
   elle-même sera déclarée non supportée, alors même que d'autres
   de ses sous-fonctionnalités le sont.
  </p></div><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-keywords-appendix.html" title="Annexe C. Mots-clés SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Annexe C. Mots-clés SQL</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="appendixes.html" title="Partie VIII. Annexes"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/features.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="features-sql-standard.html" title="D.1. Fonctionnalités supportées">D.1. Fonctionnalités supportées <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/features.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/features.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
