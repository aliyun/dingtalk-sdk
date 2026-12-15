// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkcontact_1_0.models;

import com.aliyun.tea.*;

public class ListSimpleByRoleBatchResponseBody extends TeaModel {
    @NameInMap("result")
    public ListSimpleByRoleBatchResponseBodyResult result;

    public static ListSimpleByRoleBatchResponseBody build(java.util.Map<String, ?> map) throws Exception {
        ListSimpleByRoleBatchResponseBody self = new ListSimpleByRoleBatchResponseBody();
        return TeaModel.build(map, self);
    }

    public ListSimpleByRoleBatchResponseBody setResult(ListSimpleByRoleBatchResponseBodyResult result) {
        this.result = result;
        return this;
    }
    public ListSimpleByRoleBatchResponseBodyResult getResult() {
        return this.result;
    }

    public static class ListSimpleByRoleBatchResponseBodyResultRoleUserListEmpManageScopes extends TeaModel {
        @NameInMap("deptId")
        public Long deptId;

        @NameInMap("name")
        public String name;

        public static ListSimpleByRoleBatchResponseBodyResultRoleUserListEmpManageScopes build(java.util.Map<String, ?> map) throws Exception {
            ListSimpleByRoleBatchResponseBodyResultRoleUserListEmpManageScopes self = new ListSimpleByRoleBatchResponseBodyResultRoleUserListEmpManageScopes();
            return TeaModel.build(map, self);
        }

        public ListSimpleByRoleBatchResponseBodyResultRoleUserListEmpManageScopes setDeptId(Long deptId) {
            this.deptId = deptId;
            return this;
        }
        public Long getDeptId() {
            return this.deptId;
        }

        public ListSimpleByRoleBatchResponseBodyResultRoleUserListEmpManageScopes setName(String name) {
            this.name = name;
            return this;
        }
        public String getName() {
            return this.name;
        }

    }

    public static class ListSimpleByRoleBatchResponseBodyResultRoleUserListEmp extends TeaModel {
        @NameInMap("manageScopes")
        public java.util.List<ListSimpleByRoleBatchResponseBodyResultRoleUserListEmpManageScopes> manageScopes;

        @NameInMap("name")
        public String name;

        @NameInMap("userId")
        public String userId;

        public static ListSimpleByRoleBatchResponseBodyResultRoleUserListEmp build(java.util.Map<String, ?> map) throws Exception {
            ListSimpleByRoleBatchResponseBodyResultRoleUserListEmp self = new ListSimpleByRoleBatchResponseBodyResultRoleUserListEmp();
            return TeaModel.build(map, self);
        }

        public ListSimpleByRoleBatchResponseBodyResultRoleUserListEmp setManageScopes(java.util.List<ListSimpleByRoleBatchResponseBodyResultRoleUserListEmpManageScopes> manageScopes) {
            this.manageScopes = manageScopes;
            return this;
        }
        public java.util.List<ListSimpleByRoleBatchResponseBodyResultRoleUserListEmpManageScopes> getManageScopes() {
            return this.manageScopes;
        }

        public ListSimpleByRoleBatchResponseBodyResultRoleUserListEmp setName(String name) {
            this.name = name;
            return this;
        }
        public String getName() {
            return this.name;
        }

        public ListSimpleByRoleBatchResponseBodyResultRoleUserListEmp setUserId(String userId) {
            this.userId = userId;
            return this;
        }
        public String getUserId() {
            return this.userId;
        }

    }

    public static class ListSimpleByRoleBatchResponseBodyResultRoleUserList extends TeaModel {
        @NameInMap("emp")
        public ListSimpleByRoleBatchResponseBodyResultRoleUserListEmp emp;

        @NameInMap("roleId")
        public Long roleId;

        public static ListSimpleByRoleBatchResponseBodyResultRoleUserList build(java.util.Map<String, ?> map) throws Exception {
            ListSimpleByRoleBatchResponseBodyResultRoleUserList self = new ListSimpleByRoleBatchResponseBodyResultRoleUserList();
            return TeaModel.build(map, self);
        }

        public ListSimpleByRoleBatchResponseBodyResultRoleUserList setEmp(ListSimpleByRoleBatchResponseBodyResultRoleUserListEmp emp) {
            this.emp = emp;
            return this;
        }
        public ListSimpleByRoleBatchResponseBodyResultRoleUserListEmp getEmp() {
            return this.emp;
        }

        public ListSimpleByRoleBatchResponseBodyResultRoleUserList setRoleId(Long roleId) {
            this.roleId = roleId;
            return this;
        }
        public Long getRoleId() {
            return this.roleId;
        }

    }

    public static class ListSimpleByRoleBatchResponseBodyResult extends TeaModel {
        @NameInMap("hasMore")
        public Boolean hasMore;

        @NameInMap("roleUserList")
        public java.util.List<ListSimpleByRoleBatchResponseBodyResultRoleUserList> roleUserList;

        public static ListSimpleByRoleBatchResponseBodyResult build(java.util.Map<String, ?> map) throws Exception {
            ListSimpleByRoleBatchResponseBodyResult self = new ListSimpleByRoleBatchResponseBodyResult();
            return TeaModel.build(map, self);
        }

        public ListSimpleByRoleBatchResponseBodyResult setHasMore(Boolean hasMore) {
            this.hasMore = hasMore;
            return this;
        }
        public Boolean getHasMore() {
            return this.hasMore;
        }

        public ListSimpleByRoleBatchResponseBodyResult setRoleUserList(java.util.List<ListSimpleByRoleBatchResponseBodyResultRoleUserList> roleUserList) {
            this.roleUserList = roleUserList;
            return this;
        }
        public java.util.List<ListSimpleByRoleBatchResponseBodyResultRoleUserList> getRoleUserList() {
            return this.roleUserList;
        }

    }

}
