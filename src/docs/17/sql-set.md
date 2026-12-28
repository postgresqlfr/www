---
title: "SET"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">SET</span><div class="supported-versions">Supported Versions: <a href="../18/sql-set.html">18</a> / <strong>17</strong> / <a href="../16/sql-set.html">16</a> / <a href="../15/sql-set.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-selectinto.html" title="SELECT INTO"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> SELECT INTO</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sql-set.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-set-constraints.html" title="SET CONSTRAINTS">SET CONSTRAINTS <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-SET"></a><div class="titlepage"></div><a id="id-1.9.3.174.1" class="indexterm"></a></div>

## <span class="refentrytitle">SET</span>

<div class="pgContent"><p>SET — change un paramètre d'exécution</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">SET [ SESSION | LOCAL ] <em class="replaceable"><code>paramètre_configuration</code></em> { TO | = } { <em class="replaceable"><code>valeur</code></em> | '<em class="replaceable"><code>valeur</code></em>' | DEFAULT }
SET [ SESSION | LOCAL ] TIME ZONE { <em class="replaceable"><code>valeur</code></em> | '<em class="replaceable"><code>valeur</code></em>' | LOCAL | DEFAULT }
  </pre></div>

## Description { id="id-1.9.3.174.5" }

<div class="pgContent"><p>
   La commande <code class="command">SET</code> permet de modifier les paramètres
   d'exécution. Un grand nombre de paramètres d'exécution, listés dans <a class="xref" href="runtime-config.html" title="Chapitre 19. Configuration du serveur">Chapitre 19</a>, peuvent être modifiés à la volée avec la commande
   <code class="command">SET</code>.  (Certains paramètres peuvent être modifiés
   uniquement par les superutilisateurs et les utilisateurs qui bénéficient du
   droit <code class="literal">SET</code> sur ce paramètre. Il existe aussi des paramètres
   qui ne peuvent pas être modifiés après le démarrage du serveur ou de la
   session.) <code class="command">SET</code> ne modifie que les paramètres utilisés par
   la session courante.
  </p><p>
   Certains paramètres ne peuvent être modifiés que par le superutilisateur,
   d'autres ne peuvent plus être changés après le démarrage
   du serveur ou de la session.
  </p><p>
   Si <code class="command">SET</code> ou <code class="command">SET SESSION</code> sont
   utilisés dans une transaction abandonnée par la suite, les effets de la
   commande <code class="command">SET</code> disparaissent dès l'annulation de la
   transaction. Lorsque la transaction englobant la commande est validée, les
   effets de la commande persistent jusqu'à la fin de la session, à moins
   qu'ils ne soient annulés par une autre commande <code class="command">SET</code>.
  </p><p>
   Les effets de <code class="command">SET LOCAL</code> ne durent que jusqu'à la fin
   de la transaction en cours, qu'elle soit validée ou non.
   Dans le cas particulier d'une commande <code class="command">SET</code> suivie
   par <code class="command">SET LOCAL</code> dans une même transaction, la valeur de
   <code class="command">SET LOCAL</code> est utilisée jusqu'à la fin de la transaction,
   et celle de <code class="command">SET</code> prend effet ensuite (si la
   transaction est validée).
  </p><p>
   Les effets de <code class="command">SET</code> et <code class="command">SET LOCAL</code> sont
   aussi annulés par le retour à un point de sauvegarde précédant la
   commande.
  </p><p>
   Si <code class="command">SET LOCAL</code> est utilisé à l'intérieur d'une fonction qui
   comprend l'option <code class="literal">SET</code> pour la même variable (voir
   <a class="xref" href="sql-createfunction.html" title="CREATE FUNCTION"><span class="refentrytitle">CREATE FUNCTION</span></a>),
   les effets de la commande <code class="command">SET LOCAL</code> disparaîtront à la
   sortie de la fonction ; en fait, la valeur disponible lors de l'appel
   de la fonction est restaurée de toute façon. Ceci permet l'utilisation de
   <code class="command">SET LOCAL</code> pour des modifications dynamiques et répétées
   d'un paramètre à l'intérieur d'une fonction, avec l'intérêt d'utiliser
   l'option <code class="literal">SET</code> pour sauvegarder et restaurer la valeur de
   l'appelant. Néanmoins, une commande <code class="command">SET</code> standard surcharge
   toute option <code class="literal">SET</code> de la fonction ; son effet
   persistera sauf en cas d'annulation.
  </p><div class="note"><h3 class="title">Note</h3><p>
    De <span class="productname">PostgreSQL</span> version 8.0 à 8.2, les effets de
    <code class="command">SET LOCAL</code> sont annulés suite au relachement d'un point
    de sauvegarde précédent, ou par une sortie avec succès d'un bloc d'exception
    <span class="application">PL/pgSQL</span>. Ce comportement a été modifié car
    il n'était pas du tout intuitif.
   </p></div></div>

## Paramètres { id="id-1.9.3.174.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">SESSION</code></span></dt><dd><p>
      Indique que la commande prend effet pour la session courante.
      C'est la valeur par défaut lorsque <code class="literal">SESSION</code> et
      <code class="literal">LOCAL</code> sont omis.
     </p></dd><dt><span class="term"><code class="literal">LOCAL</code></span></dt><dd><p>
      Indique que la commande n'est effective que pour la transaction
      courante. Utiliser cette option en dehors d'une transaction émet un
      avertissement et n'a aucun autre effet.
     </p></dd><dt><span class="term"><em class="replaceable"><code>paramètre_configuration</code></em></span></dt><dd><p>
      Nom d'un paramètre ajustable pendant l'exécution.
      La liste des paramètres disponibles est documentée dans
      <a class="xref" href="runtime-config.html" title="Chapitre 19. Configuration du serveur">Chapitre 19</a> et ci-dessous.
     </p></dd><dt><span class="term"><em class="replaceable"><code>valeur</code></em></span></dt><dd><p>
      Nouvelle valeur du paramètre. Les valeurs peuvent être indiquées
      sous forme de constantes de chaîne, d'identifiants, de nombres ou
      de listes de ceux-ci, séparées par des virgules, de façon approprié
      pour ce paramètre.
      <code class="literal">DEFAULT</code> peut être utilisé pour repositionner le
      paramètre à sa valeur par défaut (c'est-à-dire quelque soit la valeur
      qu'il aurait eu si aucun <code class="command">SET</code> n'avait été exécuté
      lors de cette session).
     </p></dd></dl></div><p>
   En plus des paramètres de configuration documentés dans <a class="xref" href="runtime-config.html" title="Chapitre 19. Configuration du serveur">Chapitre 19</a>, il y en a quelques autres qui ne peuvent
   être initialisés qu'avec la commande <code class="command">SET</code> ou
   ont une syntaxe spéciale.

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">SCHEMA</code></span></dt><dd><p>
       <code class="literal">SET SCHEMA '<em class="replaceable"><code>valeur</code></em>'</code> est
       un alias pour <code class="literal">SET search_path TO
        <em class="replaceable"><code>valeur</code></em></code>. Seul un schéma peut être
       précisé en utilisant cette syntaxe.
      </p></dd><dt><span class="term"><code class="literal">NAMES</code></span></dt><dd><p>
       <code class="literal">SET NAMES <em class="replaceable"><code>valeur</code></em></code> est un équivalent de
       <code class="literal">SET client_encoding TO <em class="replaceable"><code>valeur</code></em></code>.
      </p></dd><dt><span class="term"><code class="literal">SEED</code></span></dt><dd><p>
       Précise la valeur interne du générateur de nombres aléatoires
       (la fonction <code class="function">random</code>).
       Les valeurs autorisées sont des nombres à virgule flottante entre
       -1 et 1.
      </p><p>
       Le générateur de nombres aléatoires peut aussi être initialisé en
       appelant la fonction <code class="function">setseed</code> :
       </p><pre class="programlisting">SELECT setseed(<em class="replaceable"><code>valeur</code></em>);
       </pre><p>
      </p></dd><dt><span class="term"><code class="literal">TIME ZONE</code></span></dt><dd><p>
       <code class="literal">SET TIME ZONE '<em class="replaceable"><code>valeur</code></em>'</code> est équivalent à
       <code class="literal">SET timezone TO '<em class="replaceable"><code>valeur</code></em>'</code>.
       La syntaxe <code class="literal">SET TIME ZONE</code> permet d'utiliser une
       syntaxe spéciale pour indiquer le fuseau horaire.
       Quelques exemples de valeurs valides :

       </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">'America/Los_Angeles'</code></span></dt><dd><p>
           Le fuseau horaire de Berkeley, Californie.
          </p></dd><dt><span class="term"><code class="literal">'Europe/Rome'</code></span></dt><dd><p>
           Le fuseau horaire de l'Italie.
          </p></dd><dt><span class="term"><code class="literal">-7</code></span></dt><dd><p>
           Le fuseau horaire situé 7 heures à l'ouest de l'UTC (équivalent
           à PDT). Les valeurs positives sont à l'est de l'UTC.
          </p></dd><dt><span class="term"><code class="literal">INTERVAL '-08:00' HOUR TO MINUTE</code></span></dt><dd><p>
           Le fuseau horaire situé 8 heures à l'ouest de l'UTC (équivalent
           à PST).
          </p></dd><dt><span class="term"><code class="literal">LOCAL</code><br /></span><span class="term"><code class="literal">DEFAULT</code></span></dt><dd><p>
           Utilise le fuseau horaire local (c'est-à-dire la valeur
           <code class="varname">timezone</code> par défaut du serveur).
          </p></dd></dl></div><p>
      </p><p>
       Les réglages du fuseau horaire fournis en nombre ou intervalles sont
       convertis en interne en syntaxe de fuseau horaire POSIX.  Par exemple,
       après avoir effectué <code class="literal">SET TIME ZONE -7</code>, <code class="command">
        SHOW TIME ZONE</code> afficherait <code class="literal">&lt;-07&gt;+07</code>.
      </p><p>
       Les abréviations de fuseaux horaires ne sont pas acceptées par
       <code class="command">SET</code> ; voir <a class="xref" href="datatype-datetime.html#DATATYPE-TIMEZONES" title="8.5.3. Fuseaux horaires">Section 8.5.3</a>
       pour de plus amples informations sur les fuseaux horaires.
      </p></dd></dl></div><p>
  </p></div>

## Notes { id="id-1.9.3.174.7" }

<div class="pgContent"><p>
   La fonction <code class="function">set_config</code> propose des fonctionnalités
   équivalentes. Voir <a class="xref" href="functions-admin.html#FUNCTIONS-ADMIN-SET" title="9.28.1. Fonctions de configuration">Section 9.28.1</a>.
   De plus, il est possible de mettre à jour (via UPDATE) la vue système
   <a class="link" href="view-pg-settings.html" title="52.24. pg_settings"><code class="structname">pg_settings</code></a>
   pour réaliser l'équivalent de <code class="command">SET</code>.
  </p></div>

## Exemples { id="id-1.9.3.174.8" }

<div class="pgContent"><p>
   Mettre à jour le chemin de recherche :
   </p></div>

```sql
SET search_path TO my_schema, public;
   
```

<div class="pgContent"><p>
  </p><p>
   Utiliser le style de date traditionnel
   <span class="productname">POSTGRES</span> avec comme convention de saisie
   <span class="quote">« <span class="quote">les jours avant les mois</span> »</span> :
   </p><pre class="screen">SET datestyle TO postgres, dmy;
   </pre><p>
  </p><p>
   Utiliser le fuseau horaire de Berkeley, Californie :
   </p><pre class="screen">SET TIME ZONE 'America/Los_Angeles';
   </pre><p>
  </p><p>
   Utiliser le fuseau horaire de l'Italie :
   </p><pre class="screen">SET TIME ZONE 'Europe/Rome';
   </pre><p>
  </p></div>

## Compatibilité { id="id-1.9.3.174.9" }

<div class="pgContent"><p>
   <code class="literal">SET TIME ZONE</code> étend la syntaxe définie dans le standard
   SQL. Le standard ne permet que des fuseaux horaires numériques alors que
   <span class="productname">PostgreSQL</span> est plus souple dans les syntaxes
   acceptées.
   Toutes les autres fonctionnalités de <code class="literal">SET</code> sont des
   extensions de <span class="productname">PostgreSQL</span>.
  </p></div>

## Voir aussi { id="id-1.9.3.174.10" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-reset.html" title="RESET"><span class="refentrytitle">RESET</span></a>, <a class="xref" href="sql-show.html" title="SHOW"><span class="refentrytitle">SHOW</span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-selectinto.html" title="SELECT INTO"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> SELECT INTO</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sql-set.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-set-constraints.html" title="SET CONSTRAINTS">SET CONSTRAINTS <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/sql-set.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/set.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
