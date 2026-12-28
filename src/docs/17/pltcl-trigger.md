---
title: "42.6. Fonctions triggers en PL/Tcl"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="pltcl.html">PL/Tcl  --  Langage de procédures Tcl</a></span> » <span class="breadcrumb-node">Fonctions triggers en PL/Tcl</span><div class="supported-versions">Supported Versions: <a href="../18/pltcl-trigger.html">18</a> / <strong>17</strong> / <a href="../16/pltcl-trigger.html">16</a> / <a href="../15/pltcl-trigger.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="pltcl-dbaccess.html" title="42.5. Accès à la base de données depuis PL/Tcl"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 42.5. Accès à la base de données depuis PL/Tcl</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="pltcl.html" title="Chapitre 42. PL/Tcl  --  Langage de procédures Tcl"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/pltcl-trigger.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="pltcl-event-trigger.html" title="42.7. Fonctions trigger sur événement en PL/Tcl">42.7. Fonctions trigger sur événement en PL/Tcl <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 42\.6\. Fonctions triggers en PL/Tcl { id="PLTCL-TRIGGER" }

<div class="pgContent"><a id="id-1.8.9.10.2" class="indexterm"></a><p>
   Les fonctions trigger peuvent être écrites en PL/Tcl.
   <span class="productname">PostgreSQL</span> requiert qu'une fonction
   appelée en tant que trigger doit être déclarée comme une fonction
   sans arguments et retourner une valeur de type <code class="literal">trigger</code>.
  </p><p>
   L'information du gestionnaire du trigger est passée au corps de la
   fonction avec les variables suivantes :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="varname">$TG_name</code></span></dt><dd><p>
       Nom du trigger provenant de l'instruction <code class="command">CREATE
        TRIGGER</code>.
      </p></dd><dt><span class="term"><code class="varname">$TG_relid</code></span></dt><dd><p>
       L'identifiant objet de la table qui est à la cause du lancement
       du trigger.
      </p></dd><dt><span class="term"><code class="varname">$TG_table_name</code></span></dt><dd><p>
       Le nom de la table qui est à la cause du lancement
       du trigger.
      </p></dd><dt><span class="term"><code class="varname">$TG_table_schema</code></span></dt><dd><p>
       Le schéma de la table qui est à la cause du lancement
       du trigger.
      </p></dd><dt><span class="term"><code class="varname">$TG_relatts</code></span></dt><dd><p>
       Une liste Tcl des noms des colonnes de la table, préfixée avec un
       élément de liste vide. Donc, rechercher un nom de colonne dans la liste
       avec la commande <code class="function">lsearch</code> de <span class="application">Tcl</span> renvoie le
       numéro de l'élément, en commençant à 1 pour la première colonne, de la
       même façon que les colonnes sont numérotées personnellement avec
       <span class="productname">PostgreSQL</span>.
      </p></dd><dt><span class="term"><code class="varname">$TG_when</code></span></dt><dd><p>
       La chaîne <code class="literal">BEFORE</code>, <code class="literal">AFTER</code> ou
       <code class="literal">INSTEAD OF</code> suivant le type
       de l'événement du trigger.
      </p></dd><dt><span class="term"><code class="varname">$TG_level</code></span></dt><dd><p>
       La chaîne <code class="literal">ROW</code> ou <code class="literal">STATEMENT</code> suivant le type
       de l'événement du trigger.
      </p></dd><dt><span class="term"><code class="varname">$TG_op</code></span></dt><dd><p>
       La chaîne <code class="literal">INSERT</code>, <code class="literal">UPDATE</code>,
       <code class="literal">DELETE</code> ou <code class="literal">TRUNCATE</code> suivant le
       type de l'événement du trigger.
      </p></dd><dt><span class="term"><code class="varname">$NEW</code></span></dt><dd><p>
       Un tableau associatif contenant les valeurs de la nouvelle ligne de la
       table pour les actions <code class="command">INSERT</code> ou <code class="command">UPDATE</code>
       ou vide pour <code class="command">DELETE</code>. Le tableau est indexé par nom de
       colonne. Les colonnes NULL n'apparaissent pas dans le tableau.
       Ce paramètre n'est pas initialisé pour les triggers de niveau instruction.
      </p></dd><dt><span class="term"><code class="varname">$OLD</code></span></dt><dd><p>
       Un tableau associatif contenant les valeurs de l'ancienne ligne de la
       table pour les actions <code class="command">UPDATE</code> or <code class="command">DELETE</code> ou vide
       pour <code class="command">INSERT</code>. Le tableau est indexé par nom de colonne. Les
       colonnes NULL n'apparaissent pas dans le tableau.
       Ce paramètre n'est pas initialisé pour les triggers de niveau instruction.
      </p></dd><dt><span class="term"><code class="varname">$args</code></span></dt><dd><p>
       Une liste Tcl des arguments de la fonction ainsi que
       l'instruction <code class="command">CREATE TRIGGER</code>. Ces arguments sont
       aussi accessibles par <code class="literal">$1</code> ...
       <code class="literal">$<em class="replaceable"><code>n</code></em></code> dans le corps de la
       fonction.
      </p></dd></dl></div><p>
  </p><p>
   Le code de retour d'une fonction trigger peut être faite avec une
   des chaînes <code class="literal">OK</code> ou <code class="literal">SKIP</code> ou une liste
   de paires nom de colonne/valeur renvoyée par la commande Tcl
   <code class="literal">array get</code>. Si la valeur de retour est
   <code class="literal">OK</code>, l'opération (<code class="command">INSERT</code>/<code class="command">UP
    DATE</code>/<code class="command">DELETE</code>) qui a lancé le trigger
   continuera normalement. <code class="literal">SKIP</code> indique au gestionnaire
   de triggers de supprimer silencieusement l'opération pour cette
   ligne. Si une liste est renvoyée, elle indique à PL/Tcl de renvoyer la
   ligne modifiée au gestionnaire de triggers ; le contenu de la
   ligne modifiée est spécifié par les noms de colonne et par les valeurs
   dans la liste. Toute colonne non mentionné dans la liste est configuré à
   NULL. Renvoyer une ligne modifiée n'a un intérêt que pour les triggers
   niveau ligne pour <code class="literal">BEFORE</code>, <code class="command">INSERT</code> ou
   <code class="command">UPDATE</code> pour laquelle la ligne modifiée sera insérée au
   lieu de celle donnée dans <code class="varname">$NEW</code> ; ou pour les
   triggers niveau ligne <code class="literal">INSTEAD OF</code>,
   <code class="command">INSERT</code> ou <code class="command">UPDATE</code> où la ligne
   renvoyée est utilisée comme données sources pour les clauses
   <code class="command">INSERT RETURNING</code> ou <code class="command">UPDATE
    RETURNING</code>. Dans les triggers <code class="literal">BEFORE</code>
   <code class="command">DELETE</code> ou <code class="literal">INSTEAD OF</code>
   <code class="command">DELETE</code> de niveau ligne, renvoyer une ligne modifiée a
   le même effet que renvoyer <code class="literal">OK</code>, autrement dit
   l'opération continue. La valeur de retour est ignorée pour les autres
   types de triggers.
  </p><div class="tip"><h3 class="title">Astuce</h3><p>
    La liste de résultats peut être réalisée à partir une représentation en
    tableau de la ligne modifiée avec la commande Tcl <code class="literal">array
     get</code>.
   </p></div><p>
   Voici un petit exemple de fonction trigger qui force une valeur
   entière dans une table pour garder trace du nombre de mises à jour
   réalisées sur la ligne. Pour les nouvelles lignes insérées, la valeur est
   initialisée à 0 puis incrémentée à chaque opération de mise à jour.

   </p></div>

```sql
CREATE FUNCTION trigfunc_modcount() RETURNS trigger AS $$
    switch $TG_op {
        INSERT {
            set NEW($1) 0
        }
        UPDATE {
            set NEW($1) $OLD($1)
            incr NEW($1)
        }
        default {
            return OK
        }
    }
    return [array get NEW]
$$ LANGUAGE pltcl;

CREATE TABLE mytab (num integer, description text, modcnt integer);

CREATE TRIGGER trig_mytab_modcount BEFORE INSERT OR UPDATE ON mytab
    FOR EACH ROW EXECUTE FUNCTION trigfunc_modcount('modcnt');
   
```

<div class="pgContent"><p>

   Notez que la fonction trigger elle-même ne connaît pas le nom de la
   colonne ; c'est fourni avec les arguments du trigger. Ceci permet
   à la fonction trigger d'être ré-utilisée avec différentes tables.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="pltcl-dbaccess.html" title="42.5. Accès à la base de données depuis PL/Tcl"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 42.5. Accès à la base de données depuis PL/Tcl</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="pltcl.html" title="Chapitre 42. PL/Tcl  --  Langage de procédures Tcl"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/pltcl-trigger.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="pltcl-event-trigger.html" title="42.7. Fonctions trigger sur événement en PL/Tcl">42.7. Fonctions trigger sur événement en PL/Tcl <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/pltcl-trigger.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/pltcl.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
