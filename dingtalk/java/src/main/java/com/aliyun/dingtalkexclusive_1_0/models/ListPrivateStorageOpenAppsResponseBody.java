// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkexclusive_1_0.models;

import com.aliyun.tea.*;

public class ListPrivateStorageOpenAppsResponseBody extends TeaModel {
    @NameInMap("apps")
    public java.util.List<ListPrivateStorageOpenAppsResponseBodyApps> apps;

    @NameInMap("hasMore")
    public Boolean hasMore;

    @NameInMap("nextToken")
    public String nextToken;

    public static ListPrivateStorageOpenAppsResponseBody build(java.util.Map<String, ?> map) throws Exception {
        ListPrivateStorageOpenAppsResponseBody self = new ListPrivateStorageOpenAppsResponseBody();
        return TeaModel.build(map, self);
    }

    public ListPrivateStorageOpenAppsResponseBody setApps(java.util.List<ListPrivateStorageOpenAppsResponseBodyApps> apps) {
        this.apps = apps;
        return this;
    }
    public java.util.List<ListPrivateStorageOpenAppsResponseBodyApps> getApps() {
        return this.apps;
    }

    public ListPrivateStorageOpenAppsResponseBody setHasMore(Boolean hasMore) {
        this.hasMore = hasMore;
        return this;
    }
    public Boolean getHasMore() {
        return this.hasMore;
    }

    public ListPrivateStorageOpenAppsResponseBody setNextToken(String nextToken) {
        this.nextToken = nextToken;
        return this;
    }
    public String getNextToken() {
        return this.nextToken;
    }

    public static class ListPrivateStorageOpenAppsResponseBodyApps extends TeaModel {
        @NameInMap("appName")
        public String appName;

        @NameInMap("clientId")
        public String clientId;

        public static ListPrivateStorageOpenAppsResponseBodyApps build(java.util.Map<String, ?> map) throws Exception {
            ListPrivateStorageOpenAppsResponseBodyApps self = new ListPrivateStorageOpenAppsResponseBodyApps();
            return TeaModel.build(map, self);
        }

        public ListPrivateStorageOpenAppsResponseBodyApps setAppName(String appName) {
            this.appName = appName;
            return this;
        }
        public String getAppName() {
            return this.appName;
        }

        public ListPrivateStorageOpenAppsResponseBodyApps setClientId(String clientId) {
            this.clientId = clientId;
            return this;
        }
        public String getClientId() {
            return this.clientId;
        }

    }

}
