---
title: "Annexe P. Traduction française"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-node">Traduction française</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/frenchtranslation.html">17</a> / <a href="../16/frenchtranslation.html">16</a> / <a href="../15/frenchtranslation.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="app-pgreceivexlog.html" title="O.5. pg_receivexlog renommé en pg_receivewal">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="appendixes.html" title="Partie VIII. Annexes">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="biblio.html" title="Bibliographie">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">O.5. <code class="command">pg_receivexlog</code> renommé en <code class="command">pg_receivewal</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 18.6">Sommaire</a></td><td width="40%" align="right" valign="top"> Bibliographie</td></tr></table></div></div>

## Annexe P\. Traduction française { id="FRENCHTRANSLATION" }

<div class="pgContent"><p>
  Ce manuel est une traduction de la version originale. Elle est réalisée
  uniquement par des volontaires bénévolement. La dernière version à jour est
  disponible sur le site <a class="ulink" href="https://docs.postgresql.fr/" target="_top">docs.postgresql.fr</a>. Ce site est
  hébergé par l'<a class="ulink" href="https://www.postgresql.fr/" target="_top">association
  PostgreSQLFr</a>, dont le but est la promotion du logiciel PostgreSQL.  Si
  cette documentation vous a plu, <a class="ulink" href="http://www.postgresqlfr.org/adherents:adhesion" target="_top">adhérez à
  l'association</a> et, si vous en avez la possibilité, contribuez.
 </p><p>
  Cette annexe supplémentaire présente la liste des contributeurs, et la
  procédure pour remonter des informations aux traducteurs.
 </p><p>
  Voici les contributeurs par ordre alphabétique (prénom puis nom) :
  </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>Antoine</p></li><li class="listitem"><p>Bruno Levêque</p></li><li class="listitem"><p>Cédric Duprez</p></li><li class="listitem"><p>Christophe 'nah-ko' Truffier</p></li><li class="listitem"><p>Christophe Bredel</p></li><li class="listitem"><p>Christophe Courtois</p></li><li class="listitem"><p>Christophe 'KrysKool' Chauvet</p></li><li class="listitem"><p>Claude Castello</p></li><li class="listitem"><p>Claude Thomassin</p></li><li class="listitem"><p>Damien Clochard</p></li><li class="listitem"><p>Daniel Vérité</p></li><li class="listitem"><p>David Bidoc</p></li><li class="listitem"><p>Denis Laxalde</p></li><li class="listitem"><p>Emmanuel Magin</p></li><li class="listitem"><p>Emmanuel Seyman</p></li><li class="listitem"><p>Erwan Duroselle</p></li><li class="listitem"><p>Fabien Foglia</p></li><li class="listitem"><p>Fabien Grumelard</p></li><li class="listitem"><p>Flavie Perette</p></li><li class="listitem"><p>Florence Cousin</p></li><li class="listitem"><p>Franck Boudehen</p></li><li class="listitem"><p>François Suter</p></li><li class="listitem"><p>Frédéric Andres</p></li><li class="listitem"><p>Guillaume 'gleu' Lelarge</p></li><li class="listitem"><p>Hervé Dumont</p></li><li class="listitem"><p>Jacques Massé</p></li><li class="listitem"><p>Jean-Christophe 'jca' Arnu</p></li><li class="listitem"><p>Jean-Christophe Weis</p></li><li class="listitem"><p>Jean-Max Reymond</p></li><li class="listitem"><p>Jean-Michel Poure</p></li><li class="listitem"><p>Jean-Paul Argudo</p></li><li class="listitem"><p>Jehan-Guillaume 'ioguix' de Rorthais</p></li><li class="listitem"><p>Jérôme Seyler</p></li><li class="listitem"><p>Julien Moquet</p></li><li class="listitem"><p>Julien 'rjuju' Rouhaud</p></li><li class="listitem"><p>Lætitia Avrot</p></li><li class="listitem"><p>Marc Blanc</p></li><li class="listitem"><p>Marc Cousin</p></li><li class="listitem"><p>Mathieu Lafage</p></li><li class="listitem"><p>Matthieu Clavier</p></li><li class="listitem"><p>Nicolas Coudert</p></li><li class="listitem"><p>Nicolas Gollet</p></li><li class="listitem"><p>Nicolas Lutic</p></li><li class="listitem"><p>Philippe Rimbault</p></li><li class="listitem"><p>Pierre Jarillon</p></li><li class="listitem"><p>Robin Portigliatti</p></li><li class="listitem"><p>Rodolphe 'rodo' Quiedville</p></li><li class="listitem"><p>Stephan Fercot</p></li><li class="listitem"><p>Stéphane Lorek</p></li><li class="listitem"><p>Stéphane 'SAS' Schildknecht</p></li><li class="listitem"><p>Thom Brown</p></li><li class="listitem"><p>Thomas Reiss</p></li><li class="listitem"><p>Thomas Silvi</p></li><li class="listitem"><p>Vincent Picavet</p></li><li class="listitem"><p>Yves Darmaillac</p></li></ul></div><p>

  Tous ont participé en traduisant, en relisant ou en rédigeant un rapport de
  bogue. N'hésitez pas à nous signaler toute personne qui aurait été oubliée.
 </p><p>
  De même que tout logiciel peut contenir des erreurs de programmation, toute
  traduction n'est pas exempte d'erreurs : faute d'orthographe, faute de
  grammaire, erreur de saisie, voire, bien pire, contresens. Bien que l'équipe
  de traduction passe beaucoup de temps à relire la documentation traduite, il
  lui arrive de laisser passer des erreurs. Elle a donc besoin de vous.
 </p><p>
  Si vous découvrez une erreur ou si un passage n'est pas compréhensible,
  l'équipe de traduction souhaite le savoir. Pour cela, vous pouvez envoyer un
  mail au coordinateur (<a class="ulink" href="mailto:guillaume@lelarge.info" target="_top">Guillaume
  Lelarge</a>). C'est le moyen le plus simple et le plus sûr. Tout
  problème remonté sera pris en considération.
 </p></div>
