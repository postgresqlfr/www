---
title: "44.5. Fonctions de triggers"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="plpython.html">PL/Python  --  Langage de procédures Python</a></span> » <span class="breadcrumb-node">Fonctions de triggers</span><div class="supported-versions">Supported Versions: <a href="../18/plpython-trigger.html">18</a> / <strong>17</strong> / <a href="../16/plpython-trigger.html">16</a> / <a href="../15/plpython-trigger.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="plpython-do.html" title="44.4. Blocs de code anonymes">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="plpython.html" title="Chapitre 44. PL/Python  --  Langage de procédures Python">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="plpython-database.html" title="44.6. Accès à la base de données">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">44.4. Blocs de code anonymes </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 44.6. Accès à la base de données</td></tr></table></div></div>

## 44\.5\. Fonctions de triggers { id="PLPYTHON-TRIGGER" }

<div class="pgContent"><a id="id-1.8.11.13.2" class="indexterm"></a><p>
   Quand une fonction est utilisée par un trigger, le dictionnaire
   <code class="literal">TD</code> contient les valeurs relatives au trigger :
   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">TD["event"]</code></span></dt><dd><p>
       contient l'événement sous la forme d'une chaîne :
       <code class="literal">INSERT</code>, <code class="literal">UPDATE</code>,
       <code class="literal">DELETE</code>, <code class="literal">TRUNCATE</code>.
      </p></dd><dt><span class="term"><code class="literal">TD["when"]</code></span></dt><dd><p>
       contient une chaîne valant soit <code class="literal">BEFORE</code>, soit
       <code class="literal">AFTER</code> soit <code class="literal">INSTEAD OF</code>.
      </p></dd><dt><span class="term"><code class="literal">TD["level"]</code></span></dt><dd><p>
       contient une chaîne valant soit <code class="literal">ROW</code> soit
       <code class="literal">STATEMENT</code>.
      </p></dd><dt><span class="term"><code class="literal">TD["new"]</code><br /></span><span class="term"><code class="literal">TD["old"]</code></span></dt><dd><p>
       pour un trigger au niveau ligne, ces champs contiennent les lignes
       du trigger, l'ancienne version et la nouvelle version ; les deux
       champs ne sont pas forcément disponibles, ceci dépendant de l'événement
       qui a déclenché le trigger
      </p></dd><dt><span class="term"><code class="literal">TD["name"]</code></span></dt><dd><p>
       contient le nom du trigger.
      </p></dd><dt><span class="term"><code class="literal">TD["table_name"]</code></span></dt><dd><p>
       contient le nom de la table sur laquelle le trigger a été déclenché
      </p></dd><dt><span class="term"><code class="literal">TD["table_schema"]</code></span></dt><dd><p>
       contient le schéma de la table sur laquelle le trigger a été déclenché
      </p></dd><dt><span class="term"><code class="literal">TD["relid"]</code></span></dt><dd><p>
       contient l'OID de la table sur laquelle le trigger a été déclenché
      </p></dd><dt><span class="term"><code class="literal">TD["args"]</code></span></dt><dd><p>
       si la commande <code class="command">CREATE TRIGGER</code> comprend des arguments,
       ils sont disponibles dans les variables allant de
       <code class="literal">TD["args"][0]</code> à
       <code class="literal">TD["args"][<em class="replaceable"><code>n</code></em>-1]</code>.
      </p></dd></dl></div><p>
  </p><p>
   Si <code class="literal">TD["when"]</code> vaut <code class="literal">BEFORE</code> ou
   <code class="literal">INSTEAD OF</code> et si
   <code class="literal">TD["level"]</code> vaut <code class="literal">ROW</code>, vous pourriez
   renvoyer <code class="literal">None</code> ou <code class="literal">"OK"</code> à partir de la
   fonction Python pour indiquer que la ligne n'est pas modifiée,
   <code class="literal">"SKIP"</code> pour annuler l'événement ou si <code class="literal">TD["event"]</code>
   vaut <code class="command">INSERT</code> ou <code class="command">UPDATE</code>, vous
   pouvez renvoyer <code class="literal">"MODIFY"</code> pour indiquer que vous
   avez modifié la ligne. Sinon la valeur de retour est ignorée.
  </p></div>
