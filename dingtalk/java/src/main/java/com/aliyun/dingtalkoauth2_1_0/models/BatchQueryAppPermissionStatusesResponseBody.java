// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkoauth2_1_0.models;

import com.aliyun.tea.*;

public class BatchQueryAppPermissionStatusesResponseBody extends TeaModel {
    @NameInMap("permissions")
    public java.util.List<BatchQueryAppPermissionStatusesResponseBodyPermissions> permissions;

    public static BatchQueryAppPermissionStatusesResponseBody build(java.util.Map<String, ?> map) throws Exception {
        BatchQueryAppPermissionStatusesResponseBody self = new BatchQueryAppPermissionStatusesResponseBody();
        return TeaModel.build(map, self);
    }

    public BatchQueryAppPermissionStatusesResponseBody setPermissions(java.util.List<BatchQueryAppPermissionStatusesResponseBodyPermissions> permissions) {
        this.permissions = permissions;
        return this;
    }
    public java.util.List<BatchQueryAppPermissionStatusesResponseBodyPermissions> getPermissions() {
        return this.permissions;
    }

    public static class BatchQueryAppPermissionStatusesResponseBodyPermissions extends TeaModel {
        @NameInMap("code")
        public String code;

        @NameInMap("status")
        public String status;

        public static BatchQueryAppPermissionStatusesResponseBodyPermissions build(java.util.Map<String, ?> map) throws Exception {
            BatchQueryAppPermissionStatusesResponseBodyPermissions self = new BatchQueryAppPermissionStatusesResponseBodyPermissions();
            return TeaModel.build(map, self);
        }

        public BatchQueryAppPermissionStatusesResponseBodyPermissions setCode(String code) {
            this.code = code;
            return this;
        }
        public String getCode() {
            return this.code;
        }

        public BatchQueryAppPermissionStatusesResponseBodyPermissions setStatus(String status) {
            this.status = status;
            return this;
        }
        public String getStatus() {
            return this.status;
        }

    }

}
