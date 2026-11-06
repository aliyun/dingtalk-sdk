// This file is auto-generated, don't edit it. Thanks.

using System;
using System.Collections.Generic;
using System.IO;

using Tea;

namespace AlibabaCloud.SDK.Dingtalkcontact_1_0.Models
{
    public class ListSimpleByRoleBatchResponseBody : TeaModel {
        [NameInMap("result")]
        [Validation(Required=false)]
        public ListSimpleByRoleBatchResponseBodyResult Result { get; set; }
        public class ListSimpleByRoleBatchResponseBodyResult : TeaModel {
            [NameInMap("hasMore")]
            [Validation(Required=false)]
            public bool? HasMore { get; set; }

            [NameInMap("roleUserList")]
            [Validation(Required=false)]
            public List<ListSimpleByRoleBatchResponseBodyResultRoleUserList> RoleUserList { get; set; }
            public class ListSimpleByRoleBatchResponseBodyResultRoleUserList : TeaModel {
                [NameInMap("emp")]
                [Validation(Required=false)]
                public ListSimpleByRoleBatchResponseBodyResultRoleUserListEmp Emp { get; set; }
                public class ListSimpleByRoleBatchResponseBodyResultRoleUserListEmp : TeaModel {
                    [NameInMap("manageScopes")]
                    [Validation(Required=false)]
                    public List<ListSimpleByRoleBatchResponseBodyResultRoleUserListEmpManageScopes> ManageScopes { get; set; }
                    public class ListSimpleByRoleBatchResponseBodyResultRoleUserListEmpManageScopes : TeaModel {
                        [NameInMap("deptId")]
                        [Validation(Required=false)]
                        public long? DeptId { get; set; }

                        [NameInMap("name")]
                        [Validation(Required=false)]
                        public string Name { get; set; }

                    }

                    [NameInMap("name")]
                    [Validation(Required=false)]
                    public string Name { get; set; }

                    [NameInMap("userId")]
                    [Validation(Required=false)]
                    public string UserId { get; set; }

                }

                [NameInMap("roleId")]
                [Validation(Required=false)]
                public long? RoleId { get; set; }

            }

        }

    }

}
