// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkim_1_0.models;

import com.aliyun.tea.*;

public class ListOrgMessageOpenSceneGroupsArchiveDetailsHeaders extends TeaModel {
    @NameInMap("commonHeaders")
    public java.util.Map<String, String> commonHeaders;

    @NameInMap("x-acs-dingtalk-access-token")
    public String xAcsDingtalkAccessToken;

    public static ListOrgMessageOpenSceneGroupsArchiveDetailsHeaders build(java.util.Map<String, ?> map) throws Exception {
        ListOrgMessageOpenSceneGroupsArchiveDetailsHeaders self = new ListOrgMessageOpenSceneGroupsArchiveDetailsHeaders();
        return TeaModel.build(map, self);
    }

    public ListOrgMessageOpenSceneGroupsArchiveDetailsHeaders setCommonHeaders(java.util.Map<String, String> commonHeaders) {
        this.commonHeaders = commonHeaders;
        return this;
    }
    public java.util.Map<String, String> getCommonHeaders() {
        return this.commonHeaders;
    }

    public ListOrgMessageOpenSceneGroupsArchiveDetailsHeaders setXAcsDingtalkAccessToken(String xAcsDingtalkAccessToken) {
        this.xAcsDingtalkAccessToken = xAcsDingtalkAccessToken;
        return this;
    }
    public String getXAcsDingtalkAccessToken() {
        return this.xAcsDingtalkAccessToken;
    }

}
