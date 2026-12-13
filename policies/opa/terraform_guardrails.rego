package terraform.guardrails

import future.keywords.in

required_tags := {"Environment", "CostCenter", "ManagedBy"}

deny[msg] {
  rc := input.resource_changes[_]
  rc.change.actions[_] in ["create", "update"]
  tags := object.get(rc.change.after, "tags", {})
  missing := required_tags - {k | tags[k]}
  count(missing) > 0
  msg := sprintf("Resource %s is missing mandatory tags: %v", [rc.address, missing])
}

deny[msg] {
  rc := input.resource_changes[_]
  rc.type == "azurerm_storage_account"
  rc.change.after.public_network_access_enabled == true
  msg := sprintf("Storage account %s must disable public_network_access_enabled.", [rc.address])
}

deny[msg] {
  rc := input.resource_changes[_]
  rc.type == "azurerm_storage_account"
  rc.change.after.min_tls_version != "TLS1_2"
  msg := sprintf("Storage account %s must enforce TLS1_2.", [rc.address])
}
