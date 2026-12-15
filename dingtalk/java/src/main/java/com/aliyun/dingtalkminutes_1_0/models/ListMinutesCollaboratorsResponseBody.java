// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkminutes_1_0.models;

import com.aliyun.tea.*;

public class ListMinutesCollaboratorsResponseBody extends TeaModel {
    @NameInMap("groups")
    public java.util.List<ListMinutesCollaboratorsResponseBodyGroups> groups;

    @NameInMap("shareScopeConfig")
    public ListMinutesCollaboratorsResponseBodyShareScopeConfig shareScopeConfig;

    @NameInMap("shareScopeVersion")
    public Integer shareScopeVersion;

    public static ListMinutesCollaboratorsResponseBody build(java.util.Map<String, ?> map) throws Exception {
        ListMinutesCollaboratorsResponseBody self = new ListMinutesCollaboratorsResponseBody();
        return TeaModel.build(map, self);
    }

    public ListMinutesCollaboratorsResponseBody setGroups(java.util.List<ListMinutesCollaboratorsResponseBodyGroups> groups) {
        this.groups = groups;
        return this;
    }
    public java.util.List<ListMinutesCollaboratorsResponseBodyGroups> getGroups() {
        return this.groups;
    }

    public ListMinutesCollaboratorsResponseBody setShareScopeConfig(ListMinutesCollaboratorsResponseBodyShareScopeConfig shareScopeConfig) {
        this.shareScopeConfig = shareScopeConfig;
        return this;
    }
    public ListMinutesCollaboratorsResponseBodyShareScopeConfig getShareScopeConfig() {
        return this.shareScopeConfig;
    }

    public ListMinutesCollaboratorsResponseBody setShareScopeVersion(Integer shareScopeVersion) {
        this.shareScopeVersion = shareScopeVersion;
        return this;
    }
    public Integer getShareScopeVersion() {
        return this.shareScopeVersion;
    }

    public static class ListMinutesCollaboratorsResponseBodyGroupsMembers extends TeaModel {
        @NameInMap("memberType")
        public String memberType;

        @NameInMap("name")
        public String name;

        @NameInMap("openConversationId")
        public String openConversationId;

        @NameInMap("roleSubResourceIds")
        public java.util.List<String> roleSubResourceIds;

        @NameInMap("roleType")
        public String roleType;

        @NameInMap("unionId")
        public String unionId;

        public static ListMinutesCollaboratorsResponseBodyGroupsMembers build(java.util.Map<String, ?> map) throws Exception {
            ListMinutesCollaboratorsResponseBodyGroupsMembers self = new ListMinutesCollaboratorsResponseBodyGroupsMembers();
            return TeaModel.build(map, self);
        }

        public ListMinutesCollaboratorsResponseBodyGroupsMembers setMemberType(String memberType) {
            this.memberType = memberType;
            return this;
        }
        public String getMemberType() {
            return this.memberType;
        }

        public ListMinutesCollaboratorsResponseBodyGroupsMembers setName(String name) {
            this.name = name;
            return this;
        }
        public String getName() {
            return this.name;
        }

        public ListMinutesCollaboratorsResponseBodyGroupsMembers setOpenConversationId(String openConversationId) {
            this.openConversationId = openConversationId;
            return this;
        }
        public String getOpenConversationId() {
            return this.openConversationId;
        }

        public ListMinutesCollaboratorsResponseBodyGroupsMembers setRoleSubResourceIds(java.util.List<String> roleSubResourceIds) {
            this.roleSubResourceIds = roleSubResourceIds;
            return this;
        }
        public java.util.List<String> getRoleSubResourceIds() {
            return this.roleSubResourceIds;
        }

        public ListMinutesCollaboratorsResponseBodyGroupsMembers setRoleType(String roleType) {
            this.roleType = roleType;
            return this;
        }
        public String getRoleType() {
            return this.roleType;
        }

        public ListMinutesCollaboratorsResponseBodyGroupsMembers setUnionId(String unionId) {
            this.unionId = unionId;
            return this;
        }
        public String getUnionId() {
            return this.unionId;
        }

    }

    public static class ListMinutesCollaboratorsResponseBodyGroups extends TeaModel {
        @NameInMap("members")
        public java.util.List<ListMinutesCollaboratorsResponseBodyGroupsMembers> members;

        @NameInMap("title")
        public String title;

        public static ListMinutesCollaboratorsResponseBodyGroups build(java.util.Map<String, ?> map) throws Exception {
            ListMinutesCollaboratorsResponseBodyGroups self = new ListMinutesCollaboratorsResponseBodyGroups();
            return TeaModel.build(map, self);
        }

        public ListMinutesCollaboratorsResponseBodyGroups setMembers(java.util.List<ListMinutesCollaboratorsResponseBodyGroupsMembers> members) {
            this.members = members;
            return this;
        }
        public java.util.List<ListMinutesCollaboratorsResponseBodyGroupsMembers> getMembers() {
            return this.members;
        }

        public ListMinutesCollaboratorsResponseBodyGroups setTitle(String title) {
            this.title = title;
            return this;
        }
        public String getTitle() {
            return this.title;
        }

    }

    public static class ListMinutesCollaboratorsResponseBodyShareScopeConfig extends TeaModel {
        @NameInMap("roleCode")
        public String roleCode;

        @NameInMap("roleSubResourceIds")
        public java.util.List<String> roleSubResourceIds;

        @NameInMap("shareScope")
        public Integer shareScope;

        public static ListMinutesCollaboratorsResponseBodyShareScopeConfig build(java.util.Map<String, ?> map) throws Exception {
            ListMinutesCollaboratorsResponseBodyShareScopeConfig self = new ListMinutesCollaboratorsResponseBodyShareScopeConfig();
            return TeaModel.build(map, self);
        }

        public ListMinutesCollaboratorsResponseBodyShareScopeConfig setRoleCode(String roleCode) {
            this.roleCode = roleCode;
            return this;
        }
        public String getRoleCode() {
            return this.roleCode;
        }

        public ListMinutesCollaboratorsResponseBodyShareScopeConfig setRoleSubResourceIds(java.util.List<String> roleSubResourceIds) {
            this.roleSubResourceIds = roleSubResourceIds;
            return this;
        }
        public java.util.List<String> getRoleSubResourceIds() {
            return this.roleSubResourceIds;
        }

        public ListMinutesCollaboratorsResponseBodyShareScopeConfig setShareScope(Integer shareScope) {
            this.shareScope = shareScope;
            return this;
        }
        public Integer getShareScope() {
            return this.shareScope;
        }

    }

}
