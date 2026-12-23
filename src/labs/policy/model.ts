// "Cloud IAM Roles & Policies", PE-15 and PE-18: one read of a seat map, decided in eight checks. The order is that of evaluate.py.
export type Rule = 'CheckoutReads' | 'VendorReads' | 'OnlyOurEndpoint' | 'OnlyOurOrganization' | 'AWSRevokeOlderSessions' | 'ReadSeatmaps' | 'FullAWSAccess' | 'AppCeiling'
export type Rules = Record<Rule, boolean>
export const RULES: { id: Rule; where: string; kind: 'yes' | 'never' | 'limit'; says: string }[] = [
  { id: 'CheckoutReads', where: 'Bucket', kind: 'yes', says: 'The role checkout may read the seat maps.' },
  { id: 'VendorReads', where: 'Bucket', kind: 'yes', says: 'The vendor’s account may read the seat maps.' },
  { id: 'OnlyOurEndpoint', where: 'Bucket', kind: 'never', says: 'Nobody, unless the request comes through the shop’s private door.' },
  { id: 'OnlyOurOrganization', where: 'Company, over the bucket (RCP)', kind: 'never', says: 'Nobody from outside of the company.' },
  { id: 'FullAWSAccess', where: 'Company, over the shop (SCP)', kind: 'limit', says: 'The shop’s account may use everything.' },
  { id: 'ReadSeatmaps', where: 'Role checkout', kind: 'yes', says: 'May read the seat maps.' },
  { id: 'AWSRevokeOlderSessions', where: 'Role checkout', kind: 'never', says: 'Nobody with keys that were handed out before 09:41.' },
  { id: 'AppCeiling', where: 'Role checkout, its boundary', kind: 'limit', says: 'Can never do more than read files, open sessions and use keys.' },
]
export const FIRST: Rules = { CheckoutReads: true, VendorReads: true, OnlyOurEndpoint: false, OnlyOurOrganization: true, AWSRevokeOlderSessions: false, ReadSeatmaps: true, FullAWSAccess: true, AppCeiling: true }

export interface Caller { id: string; name: string; what: string; role: 'checkout' | 'report' | 'vendor'; endpoint: boolean; inside: boolean; issued: string }
export const CALLERS: Caller[] = [
  { id: 'shop', name: 'The shop', what: 'checkout, on its own server', role: 'checkout', endpoint: true, inside: true, issued: '08:40' },
  { id: 'thief', name: 'The thief', what: 'the same keys, on a laptop', role: 'checkout', endpoint: false, inside: true, issued: '08:40' },
  { id: 'report', name: 'The reports', what: 'another role of the shop', role: 'report', endpoint: true, inside: true, issued: '08:40' },
  { id: 'vendor', name: 'The vendor', what: 'another company', role: 'vendor', endpoint: false, inside: false, issued: '08:40' },
]
export const CHECKS = ['Is the signature valid?', 'What is known about the request?', 'Does a “never” fit?', 'Does the company allow it for the bucket?', 'Does the company allow it for the caller?', 'Does the bucket say yes?', 'Does the caller’s role say yes?', 'Is it inside the role’s boundary?']
export interface Answer { allow: boolean; stop: number; by: string }

export function decide(c: Caller, r: Rules): Answer {
  const no = (check: number, by: string): Answer => ({ allow: false, stop: check, by })
  if (r.OnlyOurOrganization && !c.inside) return no(3, 'OnlyOurOrganization')
  if (r.OnlyOurEndpoint && !c.endpoint) return no(3, 'OnlyOurEndpoint')
  if (r.AWSRevokeOlderSessions && c.role === 'checkout' && c.issued < '09:41') return no(3, 'AWSRevokeOlderSessions')
  if (c.role !== 'vendor' && !r.FullAWSAccess) return no(5, 'no yes')
  if (!((c.role === 'checkout' && r.CheckoutReads) || (c.role === 'vendor' && r.VendorReads))) return no(6, 'no yes')
  if (c.role === 'checkout' && !r.ReadSeatmaps) return no(7, 'no yes')
  if (c.role === 'checkout' && !r.AppCeiling) return no(8, 'not inside')
  return { allow: true, stop: 9, by: '' }
}
