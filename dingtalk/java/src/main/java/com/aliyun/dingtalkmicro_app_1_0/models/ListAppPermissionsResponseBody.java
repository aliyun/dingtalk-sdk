// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkmicro_app_1_0.models;

import com.aliyun.tea.*;

public class ListAppPermissionsResponseBody extends TeaModel {
    @NameInMap("result")
    public ListAppPermissionsResponseBodyResult result;

    public static ListAppPermissionsResponseBody build(java.util.Map<String, ?> map) throws Exception {
        ListAppPermissionsResponseBody self = new ListAppPermissionsResponseBody();
        return TeaModel.build(map, self);
    }

    public ListAppPermissionsResponseBody setResult(ListAppPermissionsResponseBodyResult result) {
        this.result = result;
        return this;
    }
    public ListAppPermissionsResponseBodyResult getResult() {
        return this.result;
    }

    public static class ListAppPermissionsResponseBodyResultPermissions extends TeaModel {
        /**
         * <strong>if can be null:</strong>
         * <p>true</p>
         */
        @NameInMap("dataScope")
        public java.util.Map<String, ?> dataScope;

        @NameInMap("permissionCode")
        public String permissionCode;

        @NameInMap("permissionInfo")
        public String permissionInfo;

        @NameInMap("permissionType")
        public String permissionType;

        public static ListAppPermissionsResponseBodyResultPermissions build(java.util.Map<String, ?> map) throws Exception {
            ListAppPermissionsResponseBodyResultPermissions self = new ListAppPermissionsResponseBodyResultPermissions();
            return TeaModel.build(map, self);
        }

        public ListAppPermissionsResponseBodyResultPermissions setDataScope(java.util.Map<String, ?> dataScope) {
            this.dataScope = dataScope;
            return this;
        }
        public java.util.Map<String, ?> getDataScope() {
            return this.dataScope;
        }

        public ListAppPermissionsResponseBodyResultPermissions setPermissionCode(String permissionCode) {
            this.permissionCode = permissionCode;
            return this;
        }
        public String getPermissionCode() {
            return this.permissionCode;
        }

        public ListAppPermissionsResponseBodyResultPermissions setPermissionInfo(String permissionInfo) {
            this.permissionInfo = permissionInfo;
            return this;
        }
        public String getPermissionInfo() {
            return this.permissionInfo;
        }

        public ListAppPermissionsResponseBodyResultPermissions setPermissionType(String permissionType) {
            this.permissionType = permissionType;
            return this;
        }
        public String getPermissionType() {
            return this.permissionType;
        }

    }

    public static class ListAppPermissionsResponseBodyResult extends TeaModel {
        @NameInMap("permissions")
        public java.util.List<ListAppPermissionsResponseBodyResultPermissions> permissions;

        public static ListAppPermissionsResponseBodyResult build(java.util.Map<String, ?> map) throws Exception {
            ListAppPermissionsResponseBodyResult self = new ListAppPermissionsResponseBodyResult();
            return TeaModel.build(map, self);
        }

        public ListAppPermissionsResponseBodyResult setPermissions(java.util.List<ListAppPermissionsResponseBodyResultPermissions> permissions) {
            this.permissions = permissions;
            return this;
        }
        public java.util.List<ListAppPermissionsResponseBodyResultPermissions> getPermissions() {
            return this.permissions;
        }

    }

}
