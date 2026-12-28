---
title: "9.29. Fonctions de trigger d'événement"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="functions.html">Fonctions et opérateurs</a></span> » <span class="breadcrumb-node">Fonctions de trigger d'événement</span><div class="supported-versions">Supported Versions: <a href="../18/functions-event-triggers.html">18</a> / <a href="../17/functions-event-triggers.html">17</a> / <strong>16</strong> / <a href="../15/functions-event-triggers.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="functions-trigger.html" title="9.28. Fonctions trigger"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 9.28. Fonctions trigger</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="functions.html" title="Chapitre 9. Fonctions et opérateurs"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/functions-event-triggers.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="functions-statistics.html" title="9.30. Fonctions d&#x27;informations statistiques">9.30. Fonctions d&#x27;informations statistiques <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 9\.29\. Fonctions de trigger d'événement { id="FUNCTIONS-EVENT-TRIGGERS" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="functions-event-triggers.html#PG-EVENT-TRIGGER-DDL-COMMAND-END-FUNCTIONS">9.29.1. Capturer les modifications à la fin d'une commande</a></span></dt><dt><span class="sect2"><a href="functions-event-triggers.html#PG-EVENT-TRIGGER-SQL-DROP-FUNCTIONS">9.29.2. Traitement des objets supprimés par une commande DDL</a></span></dt><dt><span class="sect2"><a href="functions-event-triggers.html#PG-EVENT-TRIGGER-TABLE-REWRITE-FUNCTIONS">9.29.3. Gérer un événement de réécriture de table</a></span></dt></dl></div><p>
<span class="productname">PostgreSQL</span> fournit des fonctions d'aide pour
récupérer des informations sur les triggers d'événement.
</p><p>
Pour plus d'informations sur les triggers d'événement, voir <a class="xref" href="event-triggers.html" title="Chapitre 40. Triggers sur événement">Chapitre 40</a>.
</p></div>

### 9\.29\.1\. Capturer les modifications à la fin d'une commande { id="PG-EVENT-TRIGGER-DDL-COMMAND-END-FUNCTIONS" }

<div class="pgContent"><a id="id-1.5.8.35.4.2" class="indexterm"></a><pre class="synopsis">
<code class="function">pg_event_trigger_ddl_commands</code> () → <code class="returnvalue">setof record</code>
</pre><p>
 <code class="function">pg_event_trigger_ddl_commands</code> renvoie une liste de
 commandes <acronym class="acronym">DDL</acronym> exécutées par chaque action utilisateur,
 lorsqu'elles sont appelées dans une fonction attachée à un trigger
 d'événement <code class="literal">ddl_command_end</code>. Si appelé d'un autre
 contexte, une erreur est levée.
 <code class="function">pg_event_trigger_ddl_commands</code> renvoie une ligne pour
 chaque commande de base exécutée ; certaines commandes qui sont une
 simple phrase SQL pourraient renvoyer plus d'une ligne. Cette fonction
 renvoie les colonnes suivantes :

 </p><div class="informaltable"><table class="informaltable" border="1"><colgroup><col /><col /><col /></colgroup><thead><tr><th>Nom</th><th>Type</th><th>Description</th></tr></thead><tbody><tr><td><code class="literal">classid</code></td><td><code class="type">oid</code></td><td>OID du catalogue d'appartenance de l'objet</td></tr><tr><td><code class="literal">objid</code></td><td><code class="type">oid</code></td><td>OID de l'objet lui-même</td></tr><tr><td><code class="literal">objsubid</code></td><td><code class="type">integer</code></td><td>identifiant du sous-objet (par exemple, le numéro d'attribut
      pour une colonne)</td></tr><tr><td><code class="literal">command_tag</code></td><td><code class="type">text</code></td><td>Balise de commande</td></tr><tr><td><code class="literal">object_type</code></td><td><code class="type">text</code></td><td>Type de l'objet</td></tr><tr><td><code class="literal">schema_name</code></td><td><code class="type">text</code></td><td>
      Nom du schéma d'appartenance de l'objet, s'il existe ;
      sinon <code class="literal">NULL</code>. Aucun guillemet n'est utilisé.
     </td></tr><tr><td><code class="literal">object_identity</code></td><td><code class="type">text</code></td><td>
      Texte indiquant l'identité de l'objet, qualifié du schéma. Chaque
      identifiant inclus dans l'identifié est entre guillemets si
      nécessaire.
     </td></tr><tr><td><code class="literal">in_extension</code></td><td><code class="type">boolean</code></td><td>True si la commande fait partie d'un script d'extension</td></tr><tr><td><code class="literal">command</code></td><td><code class="type">pg_ddl_command</code></td><td>
      Une représentation complète de la commande dans le format interne.
      Ceci ne peut être affiché directement mais peut être passé à d'autres
      fonctions pour obtenir différentes pièces d'information sur la
      commande.
     </td></tr></tbody></table></div><p>
</p></div>

### 9\.29\.2\. Traitement des objets supprimés par une commande DDL { id="PG-EVENT-TRIGGER-SQL-DROP-FUNCTIONS" }

<div class="pgContent"><a id="id-1.5.8.35.5.2" class="indexterm"></a><pre class="synopsis">
<code class="function">pg_event_trigger_dropped_objects</code> () → <code class="returnvalue">setof record</code>
</pre><p>
 <code class="function">pg_event_trigger_dropped_objects</code> renvoie une liste de
 tous les objets supprimés par la commande pour laquelle l'événement
 <code class="literal">sql_drop</code> a été appelé. Si elle est appelée dans un
 autre contexte, une erreur est levée. Cette fonction renvoie les colonnes
 suivantes :

 </p><div class="informaltable"><table class="informaltable" border="1"><colgroup><col /><col /><col /></colgroup><thead><tr><th>Nom</th><th>Type</th><th>Description</th></tr></thead><tbody><tr><td><code class="literal">classid</code></td><td><code class="type">oid</code></td><td>OID du catalogue d'appartenance de l'objet</td></tr><tr><td><code class="literal">objid</code></td><td><code class="type">oid</code></td><td>OID de l'objet lui-même</td></tr><tr><td><code class="literal">objsubid</code></td><td><code class="type">integer</code></td><td>Identifiant du sous-objet (par exemple le numéro d'attribut
      d'une colonne)</td></tr><tr><td><code class="literal">original</code></td><td><code class="type">boolean</code></td><td>True s'il s'agit d'un des objets racines de la suppression</td></tr><tr><td><code class="literal">normal</code></td><td><code class="type">boolean</code></td><td>
      True s'il y avait une relation de dépendance normale dans le graphe
      de dépendance amenant à cet objet
     </td></tr><tr><td><code class="literal">is_temporary</code></td><td><code class="type">boolean</code></td><td>
      True si c'était un objet temporaire
     </td></tr><tr><td><code class="literal">object_type</code></td><td><code class="type">text</code></td><td>Type de l'objet</td></tr><tr><td><code class="literal">schema_name</code></td><td><code class="type">text</code></td><td>
      Nom du schéma d'appartenance de l'objet, s'il existe ;
      sinon <code class="literal">NULL</code>. Aucun guillemet n'est utilisé.
     </td></tr><tr><td><code class="literal">object_name</code></td><td><code class="type">text</code></td><td>
      Nom de l'objet, si la combinaison du schéma et du nom peut être
      utilisée comme un identifiant unique pour l'objet ; sinon
      <code class="literal">NULL</code>. Aucun guillemet n'est utilisé, et le nom
      n'est jamais qualifié du schéma.
     </td></tr><tr><td><code class="literal">object_identity</code></td><td><code class="type">text</code></td><td>
      Texte indiquant l'identité de l'objet, qualifié du schéma. Chaque
      identifiant inclus dans l'identifié est entre guillemets si
      nécessaire.
     </td></tr><tr><td><code class="literal">address_names</code></td><td><code class="type">text[]</code></td><td>
      Un tableau qui, avec <code class="literal">object_type</code> et
      <code class="literal">address_args</code>, peut être utilisé dans la fonction
      <code class="function">pg_get_object_address</code> pour recréer l'adresse de
      l'objet dans un serveur distant contenant un objet nommé de façon
      identique et de même type.
     </td></tr><tr><td><code class="literal">address_args</code></td><td><code class="type">text[]</code></td><td>
      Complément pour <code class="literal">address_names</code>
     </td></tr></tbody></table></div><p>
</p><p>
 La fonction <code class="function">pg_event_trigger_dropped_objects</code> peut être
 utilisée dans un trigger d'événement tel que :
 </p></div>

```sql
CREATE FUNCTION test_event_trigger_for_drops()
        RETURNS event_trigger LANGUAGE plpgsql AS $$
DECLARE
    obj record;
BEGIN
    FOR obj IN SELECT * FROM pg_event_trigger_dropped_objects()
    LOOP
        RAISE NOTICE '% dropped object: % %.% %',
                     tg_tag,
                     obj.object_type,
                     obj.schema_name,
                     obj.object_name,
                     obj.object_identity;
    END LOOP;
END
$$;
CREATE EVENT TRIGGER test_event_trigger_for_drops
   ON sql_drop
   EXECUTE FUNCTION test_event_trigger_for_drops();
 
```

<div class="pgContent"><p>
</p></div>

### 9\.29\.3\. Gérer un événement de réécriture de table { id="PG-EVENT-TRIGGER-TABLE-REWRITE-FUNCTIONS" }

<div class="pgContent"><p>
 Les fonctions listées dans <a class="xref" href="functions-event-triggers.html#FUNCTIONS-EVENT-TRIGGER-TABLE-REWRITE" title="Tableau 9.104. Fonctions d'informations sur la réécriture de table">Tableau 9.104</a> fournissent des
 informations sur une table pour laquelle l'événement
 <code class="literal">table_rewrite</code> a été justement appelé. Si appelée dans
 un autre contexte, une erreur est levée.
</p><div class="table" id="FUNCTIONS-EVENT-TRIGGER-TABLE-REWRITE"><p class="title"><strong>Tableau 9.104. Fonctions d'informations sur la réécriture de table</strong></p><div class="table-contents"><table class="table" summary="Fonctions d'informations sur la réécriture de table" border="1"><colgroup><col /></colgroup><thead><tr><th class="func_table_entry"><p class="func_signature">
      Fonction
     </p>
     <p>
      Description
     </p></th></tr></thead><tbody><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.35.6.3.2.2.1.1.1.1" class="indexterm"></a>
      <code class="function">pg_event_trigger_table_rewrite_oid</code> ()
      → <code class="returnvalue">oid</code>
     </p>
     <p>
      Renvoie l'OID de la table à réécrire.
     </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
      <a id="id-1.5.8.35.6.3.2.2.2.1.1.1" class="indexterm"></a>
      <code class="function">pg_event_trigger_table_rewrite_reason</code> ()
      → <code class="returnvalue">integer</code>
     </p>
     <p>
      Renvoie un code expliquant les raisons de la réécriture. La valeur est un
      champ de bits construit à partir des valeurs suivantes :
      <code class="literal">1</code> (la persistence de la table a été modifiée),
      <code class="literal">2</code> (la valeur par défaut d'une colonne a été modifiée),
      <code class="literal">4</code> (le type de données de la colonne a été modifié) et
      <code class="literal">8</code> (la méthode d'accès à la table a été modifiée).
     </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
 Ces fonctions peuvent être utilisées dans un trigger d'événement
 ainsi :
 </p></div>

```sql
CREATE FUNCTION test_event_trigger_table_rewrite_oid()
 RETURNS event_trigger
 LANGUAGE plpgsql AS
$$
BEGIN
  RAISE NOTICE 'rewriting table % for reason %',
                pg_event_trigger_table_rewrite_oid()::regclass,
                pg_event_trigger_table_rewrite_reason();
END;
$$;

CREATE EVENT TRIGGER test_table_rewrite_oid
                  ON table_rewrite
   EXECUTE FUNCTION test_event_trigger_table_rewrite_oid();
 
```

<div class="pgContent"><p>
</p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="functions-trigger.html" title="9.28. Fonctions trigger"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 9.28. Fonctions trigger</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="functions.html" title="Chapitre 9. Fonctions et opérateurs"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/functions-event-triggers.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="functions-statistics.html" title="9.30. Fonctions d&#x27;informations statistiques">9.30. Fonctions d&#x27;informations statistiques <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/functions-event-triggers.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/func/func-event-triggers.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
