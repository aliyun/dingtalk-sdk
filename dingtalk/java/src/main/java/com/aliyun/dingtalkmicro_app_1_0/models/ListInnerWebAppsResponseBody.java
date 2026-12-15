// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkmicro_app_1_0.models;

import com.aliyun.tea.*;

public class ListInnerWebAppsResponseBody extends TeaModel {
    @NameInMap("appList")
    public java.util.List<ListInnerWebAppsResponseBodyAppList> appList;

    public static ListInnerWebAppsResponseBody build(java.util.Map<String, ?> map) throws Exception {
        ListInnerWebAppsResponseBody self = new ListInnerWebAppsResponseBody();
        return TeaModel.build(map, self);
    }

    public ListInnerWebAppsResponseBody setAppList(java.util.List<ListInnerWebAppsResponseBodyAppList> appList) {
        this.appList = appList;
        return this;
    }
    public java.util.List<ListInnerWebAppsResponseBodyAppList> getAppList() {
        return this.appList;
    }

    public static class ListInnerWebAppsResponseBodyAppListCoolAppInfo extends TeaModel {
        @NameInMap("coolAppCode")
        public String coolAppCode;

        @NameInMap("name")
        public String name;

        public static ListInnerWebAppsResponseBodyAppListCoolAppInfo build(java.util.Map<String, ?> map) throws Exception {
            ListInnerWebAppsResponseBodyAppListCoolAppInfo self = new ListInnerWebAppsResponseBodyAppListCoolAppInfo();
            return TeaModel.build(map, self);
        }

        public ListInnerWebAppsResponseBodyAppListCoolAppInfo setCoolAppCode(String coolAppCode) {
            this.coolAppCode = coolAppCode;
            return this;
        }
        public String getCoolAppCode() {
            return this.coolAppCode;
        }

        public ListInnerWebAppsResponseBodyAppListCoolAppInfo setName(String name) {
            this.name = name;
            return this;
        }
        public String getName() {
            return this.name;
        }

    }

    public static class ListInnerWebAppsResponseBodyAppListRobotInfo extends TeaModel {
        @NameInMap("name")
        public String name;

        @NameInMap("robotCode")
        public String robotCode;

        public static ListInnerWebAppsResponseBodyAppListRobotInfo build(java.util.Map<String, ?> map) throws Exception {
            ListInnerWebAppsResponseBodyAppListRobotInfo self = new ListInnerWebAppsResponseBodyAppListRobotInfo();
            return TeaModel.build(map, self);
        }

        public ListInnerWebAppsResponseBodyAppListRobotInfo setName(String name) {
            this.name = name;
            return this;
        }
        public String getName() {
            return this.name;
        }

        public ListInnerWebAppsResponseBodyAppListRobotInfo setRobotCode(String robotCode) {
            this.robotCode = robotCode;
            return this;
        }
        public String getRobotCode() {
            return this.robotCode;
        }

    }

    public static class ListInnerWebAppsResponseBodyAppList extends TeaModel {
        /**
         * <p>This parameter is required.</p>
         * 
         * <strong>example:</strong>
         * <p>1</p>
         */
        @NameInMap("agentId")
        public Long agentId;

        /**
         * <p>This parameter is required.</p>
         * 
         * <strong>example:</strong>
         * <p>111</p>
         */
        @NameInMap("appId")
        public Long appId;

        /**
         * <p>This parameter is required.</p>
         * 
         * <strong>example:</strong>
         * <p>1</p>
         */
        @NameInMap("appStatus")
        public Integer appStatus;

        @NameInMap("coolAppInfo")
        public java.util.List<ListInnerWebAppsResponseBodyAppListCoolAppInfo> coolAppInfo;

        /**
         * <strong>example:</strong>
         * <p>desc</p>
         */
        @NameInMap("desc")
        public String desc;

        /**
         * <p>This parameter is required.</p>
         * 
         * <strong>example:</strong>
         * <p>0</p>
         */
        @NameInMap("developType")
        public Integer developType;

        /**
         * <strong>example:</strong>
         * <p><a href="https://www.dingtalk.com">https://www.dingtalk.com</a></p>
         */
        @NameInMap("homepageLink")
        public String homepageLink;

        /**
         * <strong>example:</strong>
         * <p>icon</p>
         */
        @NameInMap("icon")
        public String icon;

        /**
         * <strong>example:</strong>
         * <p>name</p>
         */
        @NameInMap("name")
        public String name;

        /**
         * <strong>example:</strong>
         * <p><a href="https://www.dingtalk.com">https://www.dingtalk.com</a></p>
         */
        @NameInMap("ompLink")
        public String ompLink;

        /**
         * <strong>example:</strong>
         * <p><a href="https://www.dingtalk.com">https://www.dingtalk.com</a></p>
         */
        @NameInMap("pcHomepageLink")
        public String pcHomepageLink;

        @NameInMap("robotInfo")
        public ListInnerWebAppsResponseBodyAppListRobotInfo robotInfo;

        @NameInMap("unifiedAppId")
        public String unifiedAppId;

        public static ListInnerWebAppsResponseBodyAppList build(java.util.Map<String, ?> map) throws Exception {
            ListInnerWebAppsResponseBodyAppList self = new ListInnerWebAppsResponseBodyAppList();
            return TeaModel.build(map, self);
        }

        public ListInnerWebAppsResponseBodyAppList setAgentId(Long agentId) {
            this.agentId = agentId;
            return this;
        }
        public Long getAgentId() {
            return this.agentId;
        }

        public ListInnerWebAppsResponseBodyAppList setAppId(Long appId) {
            this.appId = appId;
            return this;
        }
        public Long getAppId() {
            return this.appId;
        }

        public ListInnerWebAppsResponseBodyAppList setAppStatus(Integer appStatus) {
            this.appStatus = appStatus;
            return this;
        }
        public Integer getAppStatus() {
            return this.appStatus;
        }

        public ListInnerWebAppsResponseBodyAppList setCoolAppInfo(java.util.List<ListInnerWebAppsResponseBodyAppListCoolAppInfo> coolAppInfo) {
            this.coolAppInfo = coolAppInfo;
            return this;
        }
        public java.util.List<ListInnerWebAppsResponseBodyAppListCoolAppInfo> getCoolAppInfo() {
            return this.coolAppInfo;
        }

        public ListInnerWebAppsResponseBodyAppList setDesc(String desc) {
            this.desc = desc;
            return this;
        }
        public String getDesc() {
            return this.desc;
        }

        public ListInnerWebAppsResponseBodyAppList setDevelopType(Integer developType) {
            this.developType = developType;
            return this;
        }
        public Integer getDevelopType() {
            return this.developType;
        }

        public ListInnerWebAppsResponseBodyAppList setHomepageLink(String homepageLink) {
            this.homepageLink = homepageLink;
            return this;
        }
        public String getHomepageLink() {
            return this.homepageLink;
        }

        public ListInnerWebAppsResponseBodyAppList setIcon(String icon) {
            this.icon = icon;
            return this;
        }
        public String getIcon() {
            return this.icon;
        }

        public ListInnerWebAppsResponseBodyAppList setName(String name) {
            this.name = name;
            return this;
        }
        public String getName() {
            return this.name;
        }

        public ListInnerWebAppsResponseBodyAppList setOmpLink(String ompLink) {
            this.ompLink = ompLink;
            return this;
        }
        public String getOmpLink() {
            return this.ompLink;
        }

        public ListInnerWebAppsResponseBodyAppList setPcHomepageLink(String pcHomepageLink) {
            this.pcHomepageLink = pcHomepageLink;
            return this;
        }
        public String getPcHomepageLink() {
            return this.pcHomepageLink;
        }

        public ListInnerWebAppsResponseBodyAppList setRobotInfo(ListInnerWebAppsResponseBodyAppListRobotInfo robotInfo) {
            this.robotInfo = robotInfo;
            return this;
        }
        public ListInnerWebAppsResponseBodyAppListRobotInfo getRobotInfo() {
            return this.robotInfo;
        }

        public ListInnerWebAppsResponseBodyAppList setUnifiedAppId(String unifiedAppId) {
            this.unifiedAppId = unifiedAppId;
            return this;
        }
        public String getUnifiedAppId() {
            return this.unifiedAppId;
        }

    }

}
